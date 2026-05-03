from sqlalchemy import Column, String, JSON, DateTime, Float, Boolean
from sqlalchemy.sql import func
from app.db.session import Base

class AuditLog(Base):
    """The Single Source of Truth for every AI decision made."""
    __tablename__ = "audit_logs"

    trace_id = Column(String, primary_key=True)
    patient_id = Column(String, index=True)
    agent_name = Column(String)
    raw_input = Column(String)
    generated_output = Column(String)
    reasoning_steps = Column(JSON)
    sources = Column(JSON)
    confidence_score = Column(Float)
    human_review_required = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())