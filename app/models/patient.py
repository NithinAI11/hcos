# ===== File: app/models/patient.py =====
from sqlalchemy import Column, String, JSON, DateTime
from sqlalchemy.sql import func
from app.db.session import Base
import uuid

class Patient(Base):
    __tablename__ = "patients"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    patient_id = Column(String, unique=True, index=True)
    demographics = Column(JSON, default={})
    
    # These were the missing columns causing the crash
    conditions = Column(JSON, default=[])
    medications = Column(JSON, default=[])
    vitals = Column(JSON, default={})
    
    timeline_summary = Column(JSON, default=[]) 
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())