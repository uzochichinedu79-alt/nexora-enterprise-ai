
from fastapi import APIRouter

from src.api.v1.endpoints import documents, status, users

api_router = APIRouter()

api_router.include_router(status.router)
api_router.include_router(users.router)
api_router.include_router(documents.router)
