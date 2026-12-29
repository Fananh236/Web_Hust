"""SQLAlchemy models for this domain."""

from __future__ import annotations

from typing import TYPE_CHECKING, List
from uuid import UUID

from sqlalchemy import ForeignKey, Index, Integer, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...core.database import Base

# ORM model classes primarily expose mapped attributes, not public methods.
# pylint: disable=too-few-public-methods, duplicate-code

if TYPE_CHECKING:
    from ..products.models import ProductVariant
    from ..users.models import User

class Cart(Base):
    """Shopping cart model."""

    __tablename__ = "carts"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    user_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", deferrable=True, initially="IMMEDIATE"),
        unique=True,
        nullable=False,
    )

    user: Mapped[User] = relationship(back_populates="cart")
    items: Mapped[List[CartItem]] = relationship(back_populates="cart")

class CartItem(Base):
    """Item stored in a shopping cart."""

    __tablename__ = "cart_items"
    __table_args__ = (Index(None, "cart_id", "variant_id", unique=True),)

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    cart_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("carts.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    variant_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("product_variants.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)

    cart: Mapped[Cart] = relationship(back_populates="items")
    variant: Mapped[ProductVariant] = relationship(back_populates="cart_items")
