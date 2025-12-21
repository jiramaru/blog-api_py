from beanie import Document, Link
from datetime import datetime
from models.user import User
from models.post import Post


class Comment(Document):
    content: str
    author: Link[User]
    post: Link[Post]
    likes: int = 0
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()

    class Settings:
        name = "comments"
