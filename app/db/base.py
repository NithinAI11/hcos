# ===== File: app/db/base.py =====
from app.db.session import Base
from app.models.patient import Patient
from app.models.audit import AuditLog
from app.models.document import DocumentHash

# This file is used by Alembic to auto-generate migrations.
# It ensures all models are registered to the metadata.