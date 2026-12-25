"""FastAPI application entry point."""

from fastapi import FastAPI

from app.api.routes.health import router as health_router

app = FastAPI(
    title="Trading AI API",
    version="0.1.0",
    description=(
        "Backend API for the Trading AI research and market-analysis platform. "
        "The initial version exposes infrastructure health only."
    ),
)

app.include_router(health_router, prefix="/api/v1")
