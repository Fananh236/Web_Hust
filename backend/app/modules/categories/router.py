"""Categories API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/categories", tags=["Categories"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "categories", "status": "ok"}
