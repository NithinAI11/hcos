# ===== File: app/agents/base_agent.py =====
import uuid
from abc import ABC, abstractmethod
from app.guardrails.safety_filter import SafetyFilter
from app.schemas.response_schema import HCOSResponse


class BaseAgent(ABC):
    def __init__(self, llm_service=None):
        self.llm = llm_service

    def run(self, context: str, patient_id: str, history: list = None) -> HCOSResponse:
        current_trace_id = str(uuid.uuid4())
        SafetyFilter.check_input(context)
        
        parsed_data, sources_placeholder, reasoning, confidence = self._execute(context, patient_id, history)
        
        raw_summary = parsed_data.get("executive_summary", "No summary provided.")
        safe_summary = SafetyFilter.enforce_output_guard(raw_summary)
        
        return HCOSResponse(
            executive_summary=safe_summary,
            clinical_findings=parsed_data.get("clinical_findings",[]),
            relationships=parsed_data.get("relationships",[]),
            suggested_queries=parsed_data.get("suggested_queries", []),
            trace_id=current_trace_id,
            sources=[], 
            reasoning_steps=reasoning,
            confidence_score=confidence
        )

    @abstractmethod
    def _execute(self, context: str, patient_id: str, history: list = None):
        """Must return (parsed_dict, sources_list, reasoning_list, confidence_float)"""
        pass