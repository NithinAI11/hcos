# ===== File: app/agents/langgraph_mdt.py =====
from typing import TypedDict, List, Dict, Any, Annotated
import operator
import json
import re
import asyncio
from langgraph.graph import StateGraph, END
from app.services.llm_service import llm_service
from app.core.logger import logger
from app.orchestrator.stream_manager import stream_manager

class PatientState(TypedDict):
    patient_id: str
    custom_query: str
    emr_facts: str
    vector_context: str
    draft_plan: str
    discussion_history: Annotated[List[str], operator.add]
    final_dossier: Dict[str, Any]

def clean_json_output(raw_str: str) -> dict:
    try:
        match = re.search(r'\{.*\}', raw_str, re.DOTALL)
        return json.loads(match.group(0) if match else raw_str)
    except:
        return {}

def strict_markdown_cleaner(text: str) -> str:
    text = re.sub(r'^#{4,6}\s*(.*)$', r'**\1**', text, flags=re.MULTILINE)
    text = re.sub(r'\s*#+\s*$', '', text, flags=re.MULTILINE)
    return text

async def node_osler_draft(state: PatientState):
    pid = state["patient_id"]
    stream_manager.push_sync(pid, {"agent": "Dr. Osler", "msg": f"Drafting professional clinical assessment..."})
    
    prompt = f"PATIENT ID: {pid}\nQUERY: {state['custom_query']}\nEMR FACTS: {state['emr_facts']}\nVECTOR CONTEXT:\n{state['vector_context']}"
    sys_prompt = """You are Dr. Osler, Chief Attending. Write a highly professional, clinical medical assessment.

    STRUCTURE REQUIRED:
    ### 1. PATIENT SUMMARY & ACTIVE PROBLEMS
    ### 2. MULTIDISCIPLINARY ASSESSMENT
    ### 3. EVIDENCE-BASED INTERVENTIONS
    ### 4. PHARMACOLOGY & SAFETY
    ### 5. TRAJECTORY & FOLLOW-UP
    
    ANTI-HALLUCINATION RULES (CRITICAL):
    1. EMR FACTS (Conditions, Medications, Vitals, Demographics) are verified SQL database facts. DO NOT CITE THEM. State them directly as clinical truth.
    2. NEVER invent fake sources like [Source: Medical Record, Page: 1] or[Source: Patient History].
    3. You MUST ONLY use citations when referencing external knowledge explicitly provided in the VECTOR CONTEXT.
    4. If you use VECTOR CONTEXT, format the citation EXACTLY as[Source: <Name>, Page: <Number>].
    5. Use precise, objective medical terminology. Avoid narrative/conversational tone."""
    
    draft = await asyncio.to_thread(llm_service.run_inference, prompt, sys_prompt)
    stream_manager.push_sync(pid, {"agent": "Dr. Osler", "msg": "Initial clinical draft complete. Requesting MDT review."})
    return {"draft_plan": draft, "discussion_history":[f"Dr. Osler's Draft:\n{draft}"]}

async def node_cardiologist(state: PatientState):
    pid = state["patient_id"]
    stream_manager.push_sync(pid, {"agent": "Dr. Heart", "msg": "Reviewing cardiovascular and systemic risks..."})
    
    prompt = f"Dr. Osler's Draft:\n{state['draft_plan']}\n\nVECTOR CONTEXT:\n{state['vector_context']}"
    sys_prompt = """You are a consulting Cardiologist. Review the clinical draft. Provide a 2-sentence objective medical critique. 
    DO NOT mention missing vector context. Focus strictly on the patient's data. If you quote a guideline, use [Source: <Name>, Page: <Number>] ONLY if it is exactly seen in the VECTOR CONTEXT."""
    
    critique = await asyncio.to_thread(llm_service.run_inference, prompt, sys_prompt)
    stream_manager.push_sync(pid, {"agent": "Dr. Heart", "msg": f"Feedback: {critique[:120]}..."})
    return {"discussion_history": [f"Cardiology Review: {critique}"]}

async def node_pharmd(state: PatientState):
    pid = state["patient_id"]
    stream_manager.push_sync(pid, {"agent": "PharmD", "msg": "Running pharmacology interaction & safety check..."})
    
    prompt = f"Current Draft:\n{state['draft_plan']}\nMedications: {state['emr_facts']}\nVECTOR CONTEXT:\n{state['vector_context']}"
    sys_prompt = """You are a Clinical Pharmacist. Review the draft for drug safety. Keep it strictly professional (2 sentences).
    NEVER hallucinate sources. EMR Facts require no citations. Use[Source: <Name>, Page: <Number>] ONLY if pulling from external VECTOR CONTEXT."""
    
    review = await asyncio.to_thread(llm_service.run_inference, prompt, sys_prompt)
    stream_manager.push_sync(pid, {"agent": "PharmD", "msg": f"Safety check complete: {review[:100]}..."})
    return {"discussion_history": [f"Pharmacy Review: {review}"]}

async def node_osler_revise(state: PatientState):
    pid = state["patient_id"]
    stream_manager.push_sync(pid, {"agent": "Dr. Osler", "msg": "Finalizing consensus and formalizing documentation..."})
    
    discussion_text = "\n\n".join(state["discussion_history"])
    prompt = f"Initial Draft:\n{state['draft_plan']}\n\nPanel Feedback:\n{discussion_text}"
    sys_prompt = """You are Dr. Osler. Rewrite your clinical assessment integrating the feedback.
    1. Maintain the 5 main headings (### 1. PATIENT SUMMARY etc).
    2. DO NOT LOSE EXISTING CITATIONS. Keep exact[Source: Name, Page: X] formats.
    3. Maintain a strict, objective, professional medical tone."""
    
    revised_plan = await asyncio.to_thread(llm_service.run_inference, prompt, sys_prompt)
    stream_manager.push_sync(pid, {"agent": "Dr. Osler", "msg": "Dossier formalized."})
    return {"draft_plan": revised_plan}

async def node_cmo_compile(state: PatientState):
    pid = state["patient_id"]
    stream_manager.push_sync(pid, {"agent": "CMO", "msg": "Structuring JSON bindings..."})
    
    sanitized_plan = strict_markdown_cleaner(state["draft_plan"])
    
    prompt = f"Analyze this finalized plan and extract EXACTLY 3-5 clinical findings:\n{sanitized_plan}"
    sys_prompt = """Extract findings into strictly formatted JSON. DO NOT deviate from this schema:
    {
      "clinical_findings":[
         {"finding": "Diagnosis/Interaction", "severity": "High", "implication": "Clinical impact"}
      ],
      "suggested_queries":["Question 1", "Question 2"],
      "confidence_score": 0.95
    }"""
    
    raw = await asyncio.to_thread(llm_service.run_inference, prompt, sys_prompt)
    data = clean_json_output(raw)
    
    normalized_findings =[]
    for f in data.get("clinical_findings",[]):
        if isinstance(f, str):
            normalized_findings.append({"finding": f, "severity": "Medium", "implication": "Needs review"})
            continue
        normalized_findings.append({
            "finding": str(f.get("finding") or f.get("condition") or "Unspecified"),
            "severity": str(f.get("severity") or "Medium").capitalize(),
            "implication": str(f.get("implication") or "Requires monitoring")
        })
        
    data["clinical_findings"] = normalized_findings
    data["executive_summary"] = sanitized_plan
    
    stream_manager.push_sync(pid, {"agent": "CMO", "msg": "Consensus reached. Ready for UI Render."})
    return {"final_dossier": data}

workflow = StateGraph(PatientState)
workflow.add_node("osler_draft", node_osler_draft)
workflow.add_node("cardiologist", node_cardiologist)
workflow.add_node("pharmd", node_pharmd)
workflow.add_node("osler_revise", node_osler_revise)
workflow.add_node("cmo_compile", node_cmo_compile)

workflow.set_entry_point("osler_draft")
workflow.add_edge("osler_draft", "cardiologist")
workflow.add_edge("cardiologist", "pharmd")
workflow.add_edge("pharmd", "osler_revise")
workflow.add_edge("osler_revise", "cmo_compile")
workflow.add_edge("cmo_compile", END)

mdt_app = workflow.compile()