# api/index.py
import sys
from pathlib import Path

# Добавляем backend в путь для импорта
backend_path = Path(__file__).parent.parent / "backend"
sys.path.append(str(backend_path))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

# Импортируем ТОЛЬКО новые эндпоинты для Vercel
from database.vercel_endpoints import router as vercel_router

app = FastAPI(title="Data Visualization API")

# CORS для фронтенда
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем только Vercel роуты
app.include_router(vercel_router, prefix="/api/database", tags=["database"])

@app.get("/api/health")
async def health_check():
    return {
        "status": "ok",
        "database_connected": os.getenv("REAL_DATABASE_URL") is not None
    }

@app.get("/api")
async def root():
    return {
        "message": "API is running",
        "endpoints": [
            "/api/health",
            "/api/database/test-connection",
            "/api/database/episode-map-points"
        ]
    }