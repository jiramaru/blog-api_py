from beanie import Document, Link
from datetime import datetime
from typing import Optional
from models.user import User
from models.category import Category


class Post(Document):
    title: str
    category: Link[Category]
    author: Link[User]
    content: str
    image_url: Optional[str] = None
    views: int = 0
    published: bool = False
    slug: Optional[str] = None
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()

    class Settings:
        name = "posts"
