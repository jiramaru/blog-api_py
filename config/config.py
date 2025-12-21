from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional
from os import getenv

# from dotenv import load_dotenv


# load_dotenv()


class Settings(BaseSettings):
    # Application settings
    app_name: str = "Blog Api"
    app_version: str = "1.0.0"
    app_debug: bool = True

    # Server Settings
    host: str = "0.0.0.0"
    port: int = 8000
    ENV: str = "development"

    # Database Settings
    mongo_uri: Optional[str] = getenv("MONGO_URI")
    database_name: Optional[str] = getenv("MONGO_DB_NAME", "blog_db")

    # JWT Settings

    # Email Settings

    class Config:

        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
