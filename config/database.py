from motor.motor_asyncio import AsyncClient, AsyncDatabase
from beanie import init_beanie
from config.config import settings
from models.user import User
from models.post import Post
from models.comment import Comment
from models.category import Category

# Global database instance
db: AsyncDatabase = None
client: AsyncClient = None


async def connect_to_mongo():
    # Connect to MongoDB
    global client, database

    try:
        client = AsyncClient(settings.mongo_uri)
        db = client[settings.database_name]
        await init_beanie(db, document_models=[User, Post, Comment, Category])
        print("Connected to MongoDB")

        # Initialize Beanie
        await init_beanie(database=db, document_models=[User, Post, Comment, Category])
        print(f"✅ MongoDB Connected: {settings.MONGO_URI}")

        return db
    except Exception as e:
        print(f"❌ MongoDB Connection Error: {e}")
        raise e


async def close_mongo_connection():
    global client
    if client:
        client.close()
        print("MongoDB connection closed")


def get_database() -> AsyncDatabase:
    global db
    return db
