"""Orders API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "orders", "status": "ok"}
