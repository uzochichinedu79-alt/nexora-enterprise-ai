
from fastapi import Depends, FastAPI

from src.api.dependencies import get_settings
from src.api.v1.router import api_router
from src.core.config import Settings
from src.core.exception_handlers import register_exception_handlers

settings = get_settings()

app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise AI Knowledge Assistant",
    version="0.1.0",
    debug=settings.DEBUG,
)

register_exception_handlers(app)

app.include_router(
    api_router,
    prefix="/api/v1",
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Nexora",
        "version": "0.1.0",
    }


@app.get("/health")
def health_check(config: Settings = Depends(get_settings)):
    return {
        "status": "healthy",
        "environment": config.ENVIRONMENT,
        "debug": config.DEBUG,
    }
