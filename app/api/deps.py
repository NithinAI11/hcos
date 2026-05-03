from fastapi import Header, HTTPException
from typing import Optional

async def verify_system_access(x_hcos_token: Optional[str] = Header(None)):
    """A simple dependency to secure the API (Stub for JWT/Auth)."""
    if x_hcos_token != "super-secret-service-token":
        raise HTTPException(status_code=401, detail="Unauthorized HCOS access")
    return True