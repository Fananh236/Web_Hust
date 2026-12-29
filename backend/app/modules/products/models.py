"""SQLAlchemy models for this domain."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING, List, Optional
from uuid import UUID

from sqlalchemy import (DateTime, ForeignKey, Integer, Numeric, String, Text,
                        Uuid, text)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...core.database import Base

# ORM model classes primarily expose mapped attributes, not public methods.
# pylint: disable=too-few-public-methods, duplicate-code

if TYPE_CHECKING:
    from ..carts.models import CartItem
    from ..categories.models import Category
    from ..orders.models import OrderItem
    from ..shops.models import Shop

class Product(Base):
    """Product model."""

    __tablename__ = "products"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    shop_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("shops.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    category_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("categories.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default=text("'DRAFT'")
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    shop: Mapped[Shop] = relationship(back_populates="products")
    category: Mapped[Category] = relationship(back_populates="products")
    images: Mapped[List[ProductImage]] = relationship(back_populates="product")
    variants: Mapped[List[ProductVariant]] = relationship(back_populates="product")

class ProductImage(Base):
    """Product image model."""

    __tablename__ = "product_images"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    product_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("products.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    url: Mapped[str] = mapped_column(Text, nullable=False)
    sort_order: Mapped[int] = mapped_column(
        Integer, nullable=False, server_default=text("0")
    )

    product: Mapped[Product] = relationship(back_populates="images")

class ProductVariant(Base):
    """Product variant model."""

    __tablename__ = "product_variants"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    product_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("products.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    sku: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    label: Mapped[str] = mapped_column(String(255), nullable=False)
    price_vnd: Mapped[Decimal] = mapped_column(Numeric(14, 0), nullable=False)
    image_url: Mapped[Optional[str]] = mapped_column(Text)

    product: Mapped[Product] = relationship(back_populates="variants")
    inventory: Mapped[Optional[Inventory]] = relationship(back_populates="variant")
    cart_items: Mapped[List[CartItem]] = relationship(back_populates="variant")
    order_items: Mapped[List[OrderItem]] = relationship(back_populates="variant")

class Inventory(Base):
    """Inventory quantities for a product variant."""

    __tablename__ = "inventory"

    variant_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("product_variants.id", deferrable=True, initially="IMMEDIATE"),
        primary_key=True,
    )
    available_qty: Mapped[int] = mapped_column(
        Integer, nullable=False, server_default=text("0")
    )
    reserved_qty: Mapped[int] = mapped_column(
        Integer, nullable=False, server_default=text("0")
    )

    variant: Mapped[ProductVariant] = relationship(back_populates="inventory")
