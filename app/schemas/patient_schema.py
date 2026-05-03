from pydantic import BaseModel, Field
from typing import List, Dict, Optional
from datetime import datetime

class ClinicalEntity(BaseModel):
    entity_type: str = Field(..., description="E.g., Condition, Medication, Lab")
    value: str = Field(..., description="The extracted value")
    context: Optional[str] = None

class PatientState(BaseModel):
    patient_id: str
    active_conditions: List[str] = Field(default_factory=list)
    recent_medications: List[str] = Field(default_factory=list)
    latest_vitals: Dict[str, str] = Field(default_factory=dict)
    timeline_events: List[Dict[str, str]] = Field(default_factory=list)
    last_updated: datetime = Field(default_factory=datetime.utcnow)