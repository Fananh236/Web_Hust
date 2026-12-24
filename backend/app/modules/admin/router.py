"""Administration API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["Administration"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "admin", "status": "ok"}
