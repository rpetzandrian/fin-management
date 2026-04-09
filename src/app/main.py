"""FastAPI application entry point."""

from app.adapters.factory import AppFactory

# Create the app using the Factory Pattern
app = AppFactory.create_app()
