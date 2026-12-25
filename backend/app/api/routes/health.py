"""Health endpoint used to verify that the API process is responding."""

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    """Stable response schema for the basic process health check."""

    status: Literal["ok"]
    service: str


@router.get("/health", response_model=HealthResponse, summary="Check API health")
async def health_check() -> HealthResponse:
    """Return a lightweight status response without querying external services."""
    return HealthResponse(status="ok", service="trading-ai-api")
