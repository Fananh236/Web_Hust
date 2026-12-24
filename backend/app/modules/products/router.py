"""Products API routes."""

from fastapi import APIRouter

router = APIRouter(prefix="/products", tags=["Products"])


@router.get("/ping")
async def ping() -> dict[str, str]:
    """Verify routing only. No business data is accessed."""
    return {"module": "products", "status": "ok"}
