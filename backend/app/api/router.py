"""Compose all domain routers under the same API version."""

from fastapi import APIRouter

from app.modules.auth.router import router as auth_router
from app.modules.users.router import router as users_router
from app.modules.shops.router import router as shops_router
from app.modules.products.router import router as products_router
from app.modules.categories.router import router as categories_router
from app.modules.carts.router import router as carts_router
from app.modules.orders.router import router as orders_router
from app.modules.admin.router import router as admin_router

router = APIRouter(prefix="/api/v1")
router.include_router(auth_router)
router.include_router(users_router)
router.include_router(shops_router)
router.include_router(products_router)
router.include_router(categories_router)
router.include_router(carts_router)
router.include_router(orders_router)
router.include_router(admin_router)
