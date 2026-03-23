from datetime import datetime, timedelta
from typing import Dict, Any

from jose import jwt
from passlib.context import CryptContext

from app.config import settings


pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto",
)

ALGORITHM = settings.ALGORITHM


def hash_password(password: str) -> str:
    normalized = (password or "").strip()

    if len(normalized) < 6:
        raise ValueError("Password must be at least 6 characters long")

    return pwd_context.hash(normalized)


def verify_password(password: str, hashed: str) -> bool:
    normalized = (password or "").strip()

    if not normalized or not hashed:
        return False

    try:
        return pwd_context.verify(normalized, hashed)
    except Exception:
        return False


def create_access_token(data: Dict[str, Any]) -> str:
    to_encode = data.copy()

    now = datetime.utcnow()
    expire = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    payload = {
        **to_encode,
        "iat": now,
        "exp": expire,
        "type": "access",
    }

    token = jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=ALGORITHM,
    )

    return token