from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from schemas.user import UserResponse
from schemas.category import CategoryResponse


class PostBase(BaseModel):
    title: str
    content: str


class PostCreate(PostBase):
    category: str  # Category ID
    image_url: Optional[str] = None


class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None
    published: Optional[bool] = None


class PostResponse(PostBase):
    id: str
    author: UserResponse
    category: CategoryResponse
    image_url: Optional[str] = None
    views: int
    published: bool
    slug: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
