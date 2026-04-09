"""Health check endpoint."""

from datetime import UTC, datetime

from fastapi import APIRouter

from app.config import settings

health_router = APIRouter()


@health_router.get("/health")
async def health_check():
    """
    Health check endpoint.

    Returns the current status of the API and its version.
    Use this to verify the API is running and reachable.
    """
    return {
        "status": "healthy",
        "version": settings.app_version,
        "app_name": settings.app_name,
        "environment": settings.app_env,
        "timestamp": datetime.now(UTC).isoformat(),
    }
