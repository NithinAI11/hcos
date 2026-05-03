# scripts/wipe_history.py
import asyncio
from sqlalchemy import text
from app.db.session import engine

async def wipe_history():
    print("🧹 Cleaning HCOS Analysis History...")
    async with engine.begin() as conn:
        await conn.execute(text("DELETE FROM audit_logs"))
    print("✅ Audit logs cleared. Restart your server for a fresh start.")

if __name__ == "__main__":
    asyncio.run(wipe_history())