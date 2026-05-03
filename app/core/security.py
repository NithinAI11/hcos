import secrets
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_token(token: str) -> bool:
    """Verifies API tokens for backend access."""
    # Stub for actual token validation
    expected_token = "super-secret-service-token"
    return secrets.compare_digest(token, expected_token)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)