"""Users API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "users", "status": "ok"}
