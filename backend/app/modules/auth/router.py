"""Authentication API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "auth", "status": "ok"}
