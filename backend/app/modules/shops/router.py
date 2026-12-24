"""Shops API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/shops", tags=["Shops"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "shops", "status": "ok"}
