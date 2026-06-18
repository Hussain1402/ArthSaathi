"""Health check endpoint."""

from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """Returns application health status."""
    return {"data": {"status": "ok", "service": "arthsaathi-backend", "version": "2.0.0"}}
