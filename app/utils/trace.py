# ===== File: app/utils/trace.py =====
from app.models.audit import AuditLog
from app.db.session import AsyncSessionLocal
from app.schemas.response_schema import HCOSResponse
import json

async def log_trace(patient_id: str, agent_name: str, raw_input: str, response: HCOSResponse):
    """Writes the exact inputs, outputs, and sources to DB for audit and history."""
    async with AsyncSessionLocal() as session:
        log_entry = AuditLog(
            trace_id=response.trace_id,
            patient_id=patient_id,
            agent_name=agent_name,
            raw_input=raw_input,
            generated_output=response.model_dump_json(), # Pydantic exact json dump
            reasoning_steps=response.reasoning_steps,
            sources=response.sources,
            confidence_score=response.confidence_score,
            human_review_required=False
        )
        session.add(log_entry)
        await session.commit()