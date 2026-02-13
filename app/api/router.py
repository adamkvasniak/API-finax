from fastapi import APIRouter

from app.api.routes import auth, health, todos
from app.core.config import settings

api_router = APIRouter()
api_router.include_router(health.router, prefix=settings.API_V1_PREFIX)
api_router.include_router(auth.router, prefix=f"{settings.API_V1_PREFIX}/auth")
api_router.include_router(todos.router, prefix=f"{settings.API_V1_PREFIX}/todos")
