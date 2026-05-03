# ===== File: main.py =====
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from app.api.routes import router as api_router
from app.core.config import settings
from app.core.logger import logger
from app.db.session import engine
from app.db.base import Base

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="HCOS: Healthcare Cognitive Operating System"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router, prefix="/api/v1")

async def evolve_database():
    """
    High-Level Self-Healing Migration Algorithm:
    Detects missing columns in existing tables and injects them dynamically.
    """
    async with engine.begin() as conn:
        # 1. Create tables if they don't exist at all
        await conn.run_sync(Base.metadata.create_all)
        
        # 2. Inspect 'patients' table specifically for new columns
        # SQLite uses PRAGMA table_info to list columns
        cursor = await conn.execute(text("PRAGMA table_info(patients)"))
        existing_columns = [row[1] for row in cursor.fetchall()]
        
        # Define the columns we expect based on the new Hybrid Architecture
        expected_additions = {
            "conditions": "JSON",
            "medications": "JSON",
            "vitals": "JSON"
        }
        
        for col, col_type in expected_additions.items():
            if col not in existing_columns:
                logger.info(f"Self-Healing: Adding missing column [{col}] to table [patients]")
                await conn.execute(text(f"ALTER TABLE patients ADD COLUMN {col} {col_type} DEFAULT '[]'"))

@app.on_event("startup")
async def startup_event():
    logger.info("HCOS Backend is starting up...")
    try:
        await evolve_database()
        logger.info("Database Synchronized.")
    except Exception as e:
        logger.error(f"Migration Failed: {e}")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)