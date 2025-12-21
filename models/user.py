from beanie import Document, Indexed
from datetime import datetime
from typing import Optional
from enum import Enum


class RoleEnum(str, Enum):
    USER = "user"
    ADMIN = "adnin"


class User(Document):
    username: Indexed(str, unique=True)
    email: Indexed(str, unique=True)
    photo_url: Optional[str] = "default-avatar.jpg"
    role: RoleEnum = RoleEnum.USER
    is_verified: bool = False
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()

    class Settings:
        name = "users"
