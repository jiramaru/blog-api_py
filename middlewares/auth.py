from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from datetime import datetime, timedelta
from config.config import settings
from utils.exceptions import UnauthorizedException
import bcrypt

security = HTTPBearer()


def hash_password(password: str) -> str:
    """Hash password"""
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password.encode(), salt).decode()


def verify_password(password: str, hashed_password: str) -> str:
    """Verify password"""
    return bcrypt.checkpw(password.encode(), hash_password.encode())


def create_access_token(user_id: str, expires_delta: timedelta = None) -> str:
    """Create JWT token"""
    if expires_delta is None:
        expires_delta = timedelta(minutes=settings.JWT_EXPIRE_MINUTES)

    expire = datetime.utcnow() + expires_delta
    to_encode = {"sub": user_id, "exp": expire}

    encoded_jwt = jwt.encode(
        to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM
    )

    return encoded_jwt


async def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(settings),
) -> bool:
    """Verify JWT token"""
    token = credentials.credentials
    try:
        payload = jwt.decode(
            token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise UnauthorizedException("Invalid token")
        return user_id
    except JWTError:
        raise UnauthorizedException("Invalid or expired token")


def get_current_id(user_id: str = Depends(verify_token)) -> str:
    """Get current user ID from token"""
    return user_id
