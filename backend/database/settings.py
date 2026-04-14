# backend/database/settings.py
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field
from pathlib import Path
import os


class Settings(BaseSettings):
    real_database_url: str = Field(
        default="postgresql+asyncpg://user:pass@localhost:5432/dbname",
        alias="REAL_DATABASE_URL"
    )

    model_config = SettingsConfigDict(
        env_file=Path(__file__).parent / ".env" if (Path(__file__).parent / ".env").exists() else None,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def db_url_for_asyncpg(self) -> str:
        """
        Возвращает URL в формате для asyncpg.
        Автоматически убирает +asyncpg из строки, если она там есть.
        """
        return self.real_database_url.replace("postgresql+asyncpg://", "postgresql://")


settings = Settings()

# Для отладки (пароль не выводится)
if os.getenv("VERCEL"):
    print(f"Vercel mode - Database configured: {'Yes' if settings.real_database_url else 'No'}")