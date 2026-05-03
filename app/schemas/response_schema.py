# ===== File: app/schemas/response_schema.py =====
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ChatMessage(BaseModel):
    role: str
    content: str

class Finding(BaseModel):
    finding: str
    severity: str
    implication: str

class ClinicalRelation(BaseModel):
    entity: str
    related_to: str
    nature: str

class HCOSResponse(BaseModel):
    executive_summary: str
    clinical_findings: List[Finding] = Field(default_factory=list)
    relationships: List[ClinicalRelation] = Field(default_factory=list)
    suggested_queries: List[str] = Field(default_factory=list)
    trace_id: str
    sources: List[Dict[str, Any]] = Field(default_factory=list)
    confidence_score: float
    reasoning_steps: List[str] = Field(default_factory=list)

class PatientIngestSchema(BaseModel):
    patient_id: str
    document_type: str
    raw_text: str
    timestamp: str

class AnalyzePayload(BaseModel):
    task_type: str = "clinical_review"
    custom_query: Optional[str] = None
    history: List[ChatMessage] = Field(default_factory=list)

class BatchIngestSchema(BaseModel):
    folder_path: str
    max_records: Optional[int] = None  # NEW: Control ingestion limit