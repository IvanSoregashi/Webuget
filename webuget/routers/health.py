from fastapi import APIRouter, HTTPException
import structlog
from datetime import datetime


logger = structlog.get_logger(__name__)

router = APIRouter()


@router.get("/health")
async def health_check():
    try:
        return {
            "status": "ok",
            "timestamp": datetime.now().isoformat() + "Z",
            "service": "webuget",
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))
