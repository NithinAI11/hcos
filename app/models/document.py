# ===== File: app/models/document.py =====
from sqlalchemy import Column, String, DateTime
from sqlalchemy.sql import func
from app.db.session import Base
import uuid

class DocumentHash(Base):
    """Stores MD5 Hashes of uploaded PDFs to prevent duplicate heavy processing."""
    __tablename__ = "document_hashes"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    file_hash = Column(String, unique=True, index=True)
    filename = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())