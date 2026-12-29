"""SQLAlchemy models for this domain."""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING, List, Optional
from uuid import UUID

from sqlalchemy import DateTime, ForeignKey, String, Text, Uuid, text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...core.database import Base

# ORM model classes primarily expose mapped attributes, not public methods.
# pylint: disable=too-few-public-methods, duplicate-code

if TYPE_CHECKING:
    from ..orders.models import Order
    from ..products.models import Product
    from ..users.models import User

class Shop(Base):
    """Seller shop model."""

    __tablename__ = "shops"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    owner_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", deferrable=True, initially="IMMEDIATE"),
        unique=True,
        nullable=False,
    )
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    logo_url: Mapped[Optional[str]] = mapped_column(Text)
    banner_url: Mapped[Optional[str]] = mapped_column(Text)
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default=text("'PENDING'")
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=False
    )

    owner: Mapped[User] = relationship(back_populates="shop")
    products: Mapped[List[Product]] = relationship(back_populates="shop")
    orders: Mapped[List[Order]] = relationship(back_populates="shop")
