from beanie import Document, Indexed
from typing import Optional
from datetime import datetime


class Category(Document):
    name: Indexed(str, unique=True)
    description: Optional[str]
    slug: Indexed(str, unique=True)
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()

    class Settings:
        name = "categories"
