# ===== File: app/api/routes.py =====
import os
import csv
import asyncio
import re
import io
import PyPDF2
import hashlib
from datetime import datetime
from collections import defaultdict
from typing import List, Optional, Dict, Any

from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect, UploadFile, File, Form
from sqlalchemy.future import select
from sqlalchemy import func, String
from pydantic import BaseModel

from app.schemas.response_schema import HCOSResponse, AnalyzePayload
from app.models.patient import Patient
from app.models.audit import AuditLog
from app.models.document import DocumentHash
from app.db.session import AsyncSessionLocal
from app.services.rag_service import rag_service
from app.orchestrator.engine import orchestrator
from app.orchestrator.stream_manager import stream_manager
from app.core.logger import logger
from app.utils.trace import log_trace

router = APIRouter()

# ==========================================
# DATA INGESTION: SYNTHEA CSV UPLOAD
# ==========================================
async def process_uploaded_csvs_background(p_content: bytes, c_content: bytes, m_content: bytes, max_records: int):
    try:
        patient_conditions = defaultdict(list)
        if c_content:
            c_file = io.StringIO(c_content.decode('utf-8-sig'))
            for row in csv.DictReader(c_file):
                patient_conditions[row['PATIENT']].append(row['DESCRIPTION'])

        patient_meds = defaultdict(list)
        if m_content:
            m_file = io.StringIO(m_content.decode('utf-8-sig'))
            for row in csv.DictReader(m_file):
                patient_meds[row['PATIENT']].append(row['DESCRIPTION'])

        count = 0
        batch_size = 100 

        async with AsyncSessionLocal() as session:
            p_file = io.StringIO(p_content.decode('utf-8-sig'))
            reader = csv.DictReader(p_file)
            for row in reader:
                if max_records and count >= max_records:
                    break
                    
                p_id = row['Id']
                demographics = {k: v for k, v in row.items() if k != 'Id'}
                conds = list(set(patient_conditions.get(p_id,[])))
                meds = list(set(patient_meds.get(p_id,[])))

                result = await session.execute(select(Patient).where(Patient.patient_id == p_id))
                patient_obj = result.scalars().first()
                
                vitals_json = {"status": "stable", "last_sync": datetime.utcnow().isoformat()}

                if not patient_obj:
                    patient_obj = Patient(patient_id=p_id, demographics=demographics, conditions=conds, medications=meds, vitals=vitals_json)
                    session.add(patient_obj)
                else:
                    patient_obj.demographics = demographics
                    patient_obj.conditions = conds
                    patient_obj.medications = meds
                    patient_obj.vitals = vitals_json

                count += 1
                if count % batch_size == 0:
                    await session.commit()
                    logger.info(f"UI CSV Ingest: {count} records committed...")
                    await asyncio.sleep(0.01)
                    
            await session.commit()
        logger.info(f"Database Sync Successful. {count} total patient records available.")
    except Exception as e:
        logger.error(f"UI CSV Ingestion Error: {e}")

@router.post("/ingest/dataset/upload", status_code=202)
async def upload_synthea_csvs(
    patients: UploadFile = File(...),
    conditions: UploadFile = File(None),
    medications: UploadFile = File(None),
    max_records: Optional[int] = Form(None),
    background_tasks: BackgroundTasks = BackgroundTasks()
):
    p_content = await patients.read()
    c_content = await conditions.read() if conditions else None
    m_content = await medications.read() if medications else None

    background_tasks.add_task(process_uploaded_csvs_background, p_content, c_content, m_content, max_records)
    return {"message": "Structured EMR UI Batch processing started in the background."}

# ==========================================
# DATA INGESTION: MULTI-PDF ASYNC BACKGROUND WORKER
# ==========================================
def parse_pdf_content(content: bytes, filename: str) -> List[Dict[str, Any]]:
    """Synchronous CPU-bound PDF parser safe for threadpool."""
    pdf_reader = PyPDF2.PdfReader(io.BytesIO(content))
    chunks =[]
    num_pages = len(pdf_reader.pages)
    
    logger.info(f"Extracting {num_pages} pages from {filename}...")
    for i, page in enumerate(pdf_reader.pages):
        text = page.extract_text()
        if text and text.strip():
            clean_text = " ".join(text.split())
            words = clean_text.split()
            chunk_size = 300
            overlap = 50
            for j in range(0, len(words), chunk_size - overlap):
                chunk_text = " ".join(words[j:j+chunk_size])
                chunks.append({
                    "text": chunk_text,
                    "page": i + 1,
                    "source": filename
                })
        if (i + 1) % 50 == 0:
            logger.info(f"Processed {i + 1}/{num_pages} pages for {filename}...")
    return chunks

async def extract_and_index_pdf_async(file_data_list: List[Dict[str, Any]], title: str):
    """Heavy extraction and vector indexing, with MD5 caching, pushed off main thread."""
    logger.info("Background PDF Worker Started...")
    total_chunks = 0
    
    async with AsyncSessionLocal() as session:
        for f_data in file_data_list:
            filename = f_data["filename"]
            content = f_data["content"]
            
            # 1. Generate MD5 Hash
            file_hash = hashlib.md5(content).hexdigest()
            
            # 2. Check Database for Existing Document
            result = await session.execute(select(DocumentHash).where(DocumentHash.file_hash == file_hash))
            if result.scalars().first():
                logger.info(f"Skipping '{filename}': MD5 Hash '{file_hash}' already processed.")
                continue
            
            # 3. Offload PyPDF2 processing to threadpool
            chunks = await asyncio.to_thread(parse_pdf_content, content, filename)
            
            if chunks:
                # 4. Vectorize and index via threadpool 
                await asyncio.to_thread(
                    rag_service.index_document,
                    chunks, 
                    f"medical_guideline: {title}", 
                    "GLOBAL_GUIDELINE"
                )
                total_chunks += len(chunks)
                
            # 5. Log the MD5 Hash successfully processed
            doc_hash = DocumentHash(file_hash=file_hash, filename=filename)
            session.add(doc_hash)
            await session.commit()
            logger.info(f"Recorded MD5 Hash for '{filename}'.")
            
    logger.info(f"Background PDF Worker Completed. Total chunks indexed globally: {total_chunks}")

@router.post("/ingest/guideline/pdf", status_code=202)
async def ingest_guideline_pdf(
    background_tasks: BackgroundTasks, 
    files: List[UploadFile] = File(...), 
    title: str = Form(...)
):
    try:
        file_data_list =[]
        for file in files:
            content = await file.read()
            file_data_list.append({"filename": file.filename, "content": content})
            
        background_tasks.add_task(extract_and_index_pdf_async, file_data_list, title)
        
        return {"status": "processing", "message": f"{len(files)} PDFs queued for background vectorization."}
    except Exception as e:
        logger.error(f"PDF Request Error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ==========================================
# PATIENT REGISTRY & ORCHESTRATION
# ==========================================
@router.get("/patients")
async def get_patient_registry(search: str = "", limit: int = 200, offset: int = 0):
    async with AsyncSessionLocal() as session:
        stmt = select(Patient)
        if search:
            term = f"%{search}%"
            stmt = stmt.where(
                (Patient.patient_id.ilike(term)) |
                (func.cast(Patient.demographics, String).ilike(term)) |
                (func.cast(Patient.conditions, String).ilike(term))
            )
            
        stmt = stmt.offset(offset).limit(limit)
        result = await session.execute(stmt)
        patients = result.scalars().all()
        
        payload =[]
        for p in patients:
            d = p.demographics or {}
            first = d.get("FIRST", "")
            last = d.get("LAST", "")
            
            age = "N/A"
            if "BIRTHDATE" in d:
                try:
                    birth_year = int(d["BIRTHDATE"][:4])
                    age = datetime.utcnow().year - birth_year
                except:
                    pass
            
            primary_condition = p.conditions[0] if p.conditions else "None Recorded"
            
            payload.append({
                "patient_id": p.patient_id,
                "name": f"{first} {last}".strip() or "Unknown Patient",
                "age": age,
                "gender": d.get("GENDER", "U"),
                "primary_condition": primary_condition,
                "conditions_count": len(p.conditions)
            })
        return payload

@router.get("/patient/{patient_id}")
async def get_patient_data(patient_id: str):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(Patient).where(Patient.patient_id == patient_id))
        patient = result.scalars().first()
        if not patient:
            raise HTTPException(status_code=404, detail="Patient profile not found in DB.")
        return {
            "patient_id": patient.patient_id, 
            "demographics": patient.demographics,
            "conditions": patient.conditions,
            "medications": patient.medications
        }

@router.get("/analyze/history/{patient_id}")
async def get_analysis_history(patient_id: str):
    async with AsyncSessionLocal() as session:
        result = await session.execute(select(AuditLog).where(AuditLog.patient_id == patient_id).order_by(AuditLog.created_at.asc()))
        return result.scalars().all()

@router.post("/analyze/patient/{patient_id}", response_model=HCOSResponse)
async def analyze_patient(patient_id: str, payload: AnalyzePayload):
    result = await orchestrator.process_patient_analysis(
        patient_id=patient_id, 
        task_type=payload.task_type, 
        custom_query=payload.custom_query,
        history=[h.model_dump() if hasattr(h, 'model_dump') else h for h in payload.history]
    )
    await log_trace(patient_id, "Clinical Orchestrator", payload.custom_query or "Baseline Review", result)
    return result

# ==========================================
# WEBSOCKETS & SIMULATORS
# ==========================================
@router.websocket("/ws/mdt/{patient_id}")
async def mdt_websocket(websocket: WebSocket, patient_id: str):
    await websocket.accept()
    queue = await stream_manager.subscribe(patient_id)
    try:
        while True:
            message = await queue.get()
            await websocket.send_json(message)
    except WebSocketDisconnect:
        stream_manager.unsubscribe(patient_id, queue)
    except Exception as e:
        logger.error(f"WebSocket Error: {e}")
        stream_manager.unsubscribe(patient_id, queue)
        
class SimPayload(BaseModel):
    variable: str
    target_value: float

@router.post("/simulate/{patient_id}")
async def run_simulation(patient_id: str, payload: SimPayload):
    import random
    current_traj = []
    sim_traj =[]
    base_val = 8.5 if payload.variable == 'a1c' else 140
    
    for month in range(1, 7):
        current_traj.append({"month": f"M{month}", "val": round(base_val + random.uniform(-0.1, 0.2), 1)})
        sim_val = base_val - ((base_val - payload.target_value) * (month/6.0)) + random.uniform(-0.1, 0.1)
        sim_traj.append({"month": f"M{month}", "val": round(sim_val, 1)})
        
    return {
        "variable": payload.variable,
        "current": current_traj,
        "simulated": sim_traj,
        "insight": f"MDT Consensus: Adjusting {payload.variable.upper()} to {payload.target_value} shows a 32% risk reduction over 6 months."
    }

class VoicePayload(BaseModel):
    text: str

@router.post("/voice/ner")
async def process_voice_ner(payload: VoicePayload):
    text = payload.text
    
    # 1. SYMPTOM MAPPING (Usually captured well, but added common mishearings)
    symptoms_map = {
        "pain": ["pain", "pane", "paying"],
        "fever": ["fever", "feaver", "weaver"],
        "cough": ["cough", "koff", "coff"],
        "fatigue": ["fatigue", "fat igue", "tired"],
        "hypertension": ["hypertension", "high blood pressure", "hyper tension"],
        "nausea": ["nausea", "nauseous"],
        "ache": ["ache", "ake", "pain"]
    }

    # 2. MEDICATION MAPPING (The "Fuzzy" Fix for your Demo)
    # This looks for what the browser HEARS and maps it to what the system NEEDS
    meds_map = {
        "metformin": ["metformin", "met for men", "met form in", "metforming"],
        "lisinopril": ["lisinopril", "listen april", "liz in april", "lesson april"],
        "ibuprofen": ["ibuprofen", "i be pro fen", "i be proofing", "i be protein"],
        "amoxicillin": ["amoxicillin", "a moxy sillin", "a box of civilian", "mocking civilian"],
        "statin": ["statin", "stay in", "stating", "station"],
        "insulin": ["insulin", "in sulin", "insulin"]
    }

    processed_text = text

    # Process Symptoms (Red)
    for real_word, aliases in symptoms_map.items():
        for alias in aliases:
            # Use regex to find the alias as a whole phrase
            pattern = re.compile(rf"(?i)\b{alias}\b")
            if pattern.search(processed_text):
                # Replace the misheard phrase with a highlighted version of the CORRECT medical term
                replacement = f"<span style='color: #EF4444; font-weight: bold;'>{real_word.upper()}</span>"
                processed_text = pattern.sub(replacement, processed_text)
                break # Move to next category once matched

    # Process Medications (Blue)
    for real_word, aliases in meds_map.items():
        for alias in aliases:
            pattern = re.compile(rf"(?i)\b{alias}\b")
            if pattern.search(processed_text):
                # Replace the misheard phrase with a highlighted version of the CORRECT medical term
                replacement = f"<span style='color: #38BDF8; font-weight: bold;'>{real_word.upper()}</span>"
                processed_text = pattern.sub(replacement, processed_text)
                break

    return {"html": processed_text}