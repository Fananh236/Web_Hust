"""SQLAlchemy models for this domain."""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING, Any, List, Optional
from uuid import UUID

from sqlalchemy import (DateTime, ForeignKey, Integer, Numeric, String, Uuid,
                        text)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...core.database import Base

# ORM model classes primarily expose mapped attributes, not public methods.
# pylint: disable=too-few-public-methods, duplicate-code

if TYPE_CHECKING:
    from ..products.models import ProductVariant
    from ..reviews.models import Review
    from ..shops.models import Shop
    from ..users.models import User

class Voucher(Base):
    """Discount voucher model."""

    __tablename__ = "vouchers"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    code: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    discount_vnd: Mapped[Decimal] = mapped_column(Numeric(14, 0), nullable=False)
    valid_from: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))
    valid_until: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))

    checkout_groups: Mapped[List[CheckoutGroup]] = relationship(
        back_populates="voucher"
    )

class CheckoutGroup(Base):
    """Checkout group shared by orders and payments."""

    __tablename__ = "checkout_groups"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    user_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    voucher_id: Mapped[Optional[UUID]] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("vouchers.id", deferrable=True, initially="IMMEDIATE"),
    )
    discount_vnd: Mapped[Decimal] = mapped_column(
        Numeric(14, 0), nullable=False, server_default=text("0")
    )
    total_vnd: Mapped[Decimal] = mapped_column(Numeric(14, 0), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    user: Mapped[User] = relationship(back_populates="checkout_groups")
    voucher: Mapped[Optional[Voucher]] = relationship(back_populates="checkout_groups")
    orders: Mapped[List[Order]] = relationship(back_populates="checkout_group")
    payments: Mapped[List[Payment]] = relationship(back_populates="checkout_group")

class Order(Base):
    """Shop-specific order model from the supplied schema."""

    __tablename__ = "orders"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    checkout_group_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("checkout_groups.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    user_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    shop_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("shops.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    status: Mapped[str] = mapped_column(String(30), nullable=False)
    total_vnd: Mapped[Decimal] = mapped_column(Numeric(14, 0), nullable=False)
    shipping_address: Mapped[Any] = mapped_column(JSONB, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    checkout_group: Mapped[CheckoutGroup] = relationship(back_populates="orders")
    user: Mapped[User] = relationship(back_populates="orders")
    shop: Mapped[Shop] = relationship(back_populates="orders")
    items: Mapped[List[OrderItem]] = relationship(back_populates="order")

class OrderItem(Base):
    """Purchased product variant snapshot."""

    __tablename__ = "order_items"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    order_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("orders.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    variant_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("product_variants.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    product_name: Mapped[str] = mapped_column(String(255), nullable=False)
    variant_label: Mapped[str] = mapped_column(String(255), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    unit_price_vnd: Mapped[Decimal] = mapped_column(Numeric(14, 0), nullable=False)

    order: Mapped[Order] = relationship(back_populates="items")
    variant: Mapped[ProductVariant] = relationship(back_populates="order_items")
    review: Mapped[Optional[Review]] = relationship(back_populates="order_item")

class Payment(Base):
    """Payment record for a checkout group."""

    __tablename__ = "payments"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    checkout_group_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("checkout_groups.id", deferrable=True, initially="IMMEDIATE"),
        nullable=False,
    )
    provider: Mapped[str] = mapped_column(String(20), nullable=False)
    status: Mapped[str] = mapped_column(String(20), nullable=False)
    amount_vnd: Mapped[Decimal] = mapped_column(Numeric(14, 0), nullable=False)
    gateway_txn_ref: Mapped[Optional[str]] = mapped_column(
        String(100), unique=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    checkout_group: Mapped[CheckoutGroup] = relationship(back_populates="payments")
