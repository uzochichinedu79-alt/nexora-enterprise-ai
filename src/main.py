
from fastapi import Depends, FastAPI

from src.api.dependencies import get_settings
from src.api.v1.router import api_router
from src.core.config import settings, Settings


app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
)


@app.get("/")
async def root():
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "version": settings.APP_VERSION,
        "status": "running",
    }


@app.get("/health")
async def health_check(
    config: Settings = Depends(get_settings),
):
    return {
        "status": "healthy",
        "application": config.APP_NAME,
        "version": config.APP_VERSION,
        "environment": config.ENVIRONMENT,
        "debug": config.DEBUG,
        "is_production": config.is_production,
    }


app.include_router(
    api_router,
    prefix="/api/v1",
)
