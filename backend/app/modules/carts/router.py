"""Cart API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "carts", "status": "ok"}
