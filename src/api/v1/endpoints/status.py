
from fastapi import APIRouter


router = APIRouter()


@router.get("/status")
async def api_status():
    return {
        "message": "Nexora API is operational",
        "version": "v1",
        "status": "active",
    }
