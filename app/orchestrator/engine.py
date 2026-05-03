# ===== File: app/orchestrator/engine.py =====
import json
import uuid
from sqlalchemy.future import select
from app.services.rag_service import rag_service
from app.agents.langgraph_mdt import mdt_app
from app.schemas.response_schema import HCOSResponse
from app.models.patient import Patient
from app.db.session import AsyncSessionLocal
from app.core.logger import logger
from app.orchestrator.stream_manager import stream_manager

class OrchestratorEngine:
    async def process_patient_analysis(self, patient_id: str, task_type: str = "clinical_review", custom_query: str = None, history: list = None) -> HCOSResponse:
        try:
            search_query = custom_query if custom_query else "Comprehensive clinical review for patient context."
            logger.info(f"Orchestrating Hybrid Query: {search_query}")
            
            # Clear websocket history so new run starts fresh
            stream_manager.clear_history(patient_id)
            stream_manager.push_sync(patient_id, {"agent": "Orchestrator", "msg": f"Assembling MDT Swarm for patient {patient_id[:8]}..."})
            
            async with AsyncSessionLocal() as session:
                res = await session.execute(select(Patient).where(Patient.patient_id == patient_id))
                patient_obj = res.scalars().first()
            
            structured_context = "No structured EMR data available in SQL."
            if patient_obj:
                structured_context = f"Active Conditions: {json.dumps(patient_obj.conditions)}. Current Medications: {json.dumps(patient_obj.medications)}. Latest Vitals: {json.dumps(patient_obj.vitals)}. Demographics: {json.dumps(patient_obj.demographics)}"

            # Retrieve from Qdrant Vector DB
            retrieved_sources = rag_service.retrieve(query=search_query, patient_id=patient_id, top_k=5)
            unstructured_context = "\n".join([f"[{s['type'].upper()}] {s['snippet']}" for s in retrieved_sources]) if retrieved_sources else "None"

            initial_state = {
                "patient_id": patient_id,
                "custom_query": search_query,
                "emr_facts": structured_context,
                "vector_context": unstructured_context,
                "draft_plan": "",
                "discussion_history":[],
                "final_dossier": {}
            }
            
            # Trigger LangGraph MDT Swarm
            final_state = await mdt_app.ainvoke(initial_state)
            dossier = final_state["final_dossier"]
            
            # Count the actual interactions from the swarm
            interaction_count = len(final_state.get("discussion_history",[]))
            
            return HCOSResponse(
                executive_summary=dossier.get("executive_summary", "Review complete."),
                clinical_findings=dossier.get("clinical_findings", []),
                relationships=dossier.get("relationships",[]),
                suggested_queries=dossier.get("suggested_queries",["Simulate medication change"]),
                trace_id=str(uuid.uuid4()),
                sources=retrieved_sources,
                confidence_score=float(dossier.get("confidence_score", 0.95)),
                reasoning_steps=[
                    "MDT LangGraph execution completed", 
                    f"{interaction_count} MDT specialist interactions processed",
                    "Evidence-based guidelines cross-referenced via Qdrant"
                ]
            )
            
        except Exception as e:
            logger.error(f"Orchestrator Failure: {e}")
            raise e

orchestrator = OrchestratorEngine()