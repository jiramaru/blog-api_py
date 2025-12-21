from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from schemas.user import UserResponse


class CommentBase(BaseModel):
    content: str


class CommentCreate(CommentBase):
    pass


class CommentUpdate(BaseModel):
    content: Optional[str] = None


class CommentResponse(CommentBase):
    id: str
    author: UserResponse
    post: str  # Post ID
    likes: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
