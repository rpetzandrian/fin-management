"""AppFactory — Factory Pattern for creating the FastAPI application."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings


class AppFactory:
    """
    Factory class that assembles and configures the FastAPI application.

    Usage:
        app = AppFactory.create_app()

    This pattern ensures:
    - Consistent app configuration across environments
    - Easy to add middleware, routers, and event handlers
    - Single place to manage app lifecycle
    """

    @staticmethod
    def create_app() -> FastAPI:
        """Create and configure the FastAPI application."""

        @asynccontextmanager
        async def lifespan(app: FastAPI):
            """Application lifecycle — startup & shutdown events."""
            # --- Startup ---
            print(f"🚀 Starting {settings.app_name} v{settings.app_version}")
            print(f"📦 Environment: {settings.app_env}")
            yield
            # --- Shutdown ---
            print(f"🛑 Shutting down {settings.app_name}")

        app = FastAPI(
            title=settings.app_name,
            version=settings.app_version,
            description="Sistem Manajemen Keuangan Rental Mobil — Car Rental Financial Management System",
            lifespan=lifespan,
            docs_url="/docs" if settings.debug else None,
            redoc_url="/redoc" if settings.debug else None,
        )

        # --- Middleware ---
        AppFactory._configure_middleware(app)

        # --- Routers ---
        AppFactory._register_routers(app)

        return app

    @staticmethod
    def _configure_middleware(app: FastAPI) -> None:
        """Add middleware to the application."""
        app.add_middleware(
            CORSMiddleware,
            allow_origins=["*"],  # TODO: restrict in production
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

    @staticmethod
    def _register_routers(app: FastAPI) -> None:
        """Register all API routers."""
        from app.adapters.api.v1.router import api_v1_router

        app.include_router(api_v1_router, prefix="/api/v1")
