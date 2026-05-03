# scripts/ingest_guidelines.py
import asyncio
from app.services.rag_service import rag_service
from app.core.logger import logger

# Real excerpts from the American Diabetes Association (ADA) Guidelines
MEDICAL_KNOWLEDGE =[
    "ADA Guideline 2024: For patients with Type 2 Diabetes and an A1C > 8.0%, immediate escalation of therapy is recommended. Consider initiating basal insulin or a GLP-1 receptor agonist.",
    "AHA Hypertension Guideline: For adult patients with confirmed hypertension and known cardiovascular disease, the target blood pressure is < 130/80 mmHg.",
    "Kidney Disease (KDIGO): In patients with chronic kidney disease (CKD) and Type 2 Diabetes, the use of SGLT2 inhibitors is strongly recommended to slow CKD progression."
]

def load_guidelines():
    logger.info("Ingesting Global Medical Knowledge into Vector DB...")
    
    # We use a special patient_id="GLOBAL_GUIDELINE" so the AI knows this isn't patient data, but medical truth.
    rag_service.index_document(
        chunks=MEDICAL_KNOWLEDGE, 
        source_type="medical_guideline", 
        patient_id="GLOBAL_GUIDELINE"
    )
    logger.info("Medical Guidelines successfully vectorized and stored.")

if __name__ == "__main__":
    load_guidelines()