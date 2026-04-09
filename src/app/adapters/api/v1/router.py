"""API v1 router — aggregates all v1 endpoints."""

from fastapi import APIRouter

from app.adapters.api.v1.auth import auth_router
from app.adapters.api.v1.health import health_router

api_v1_router = APIRouter()

# --- Register sub-routers ---
api_v1_router.include_router(health_router, tags=["Health"])
api_v1_router.include_router(auth_router, prefix="/auth", tags=["Auth"])
