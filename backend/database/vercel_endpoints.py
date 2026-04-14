# backend/database/vercel_endpoints.py
from fastapi import APIRouter, HTTPException
import asyncpg
from database.settings import settings

router = APIRouter()

@router.get("/test-connection")
async def test_connection():
    """Тестовый эндпоинт для проверки подключения к БД"""
    try:
        db_url = settings.db_url_for_asyncpg
        conn = await asyncpg.connect(db_url)
        version = await conn.fetchval("SELECT version()")
        await conn.close()
        return {
            "success": True,
            "message": "Database connected successfully",
            "version": version
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

@router.get("/episode-map-points")
async def get_episode_map_points():
    """Получение данных для семантической карты"""
    try:
        db_url = settings.db_url_for_asyncpg
        conn = await asyncpg.connect(db_url)
        # Замените на вашу реальную таблицу
        rows = await conn.fetch("SELECT * FROM episode_map_points LIMIT 100")
        await conn.close()
        return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))