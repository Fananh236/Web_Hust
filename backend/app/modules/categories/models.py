"""SQLAlchemy models for this domain."""

from __future__ import annotations

from typing import TYPE_CHECKING, List, Optional
from uuid import UUID

from sqlalchemy import ForeignKey, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...core.database import Base

# ORM model classes primarily expose mapped attributes, not public methods.
# pylint: disable=too-few-public-methods, duplicate-code

if TYPE_CHECKING:
    from ..products.models import Product

class Category(Base):
    """Product category model."""

    __tablename__ = "categories"

    id: Mapped[UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True)
    parent_id: Mapped[Optional[UUID]] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("categories.id", deferrable=True, initially="IMMEDIATE"),
    )
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    image_url: Mapped[Optional[str]] = mapped_column(Text)

    parent: Mapped[Optional[Category]] = relationship(
        back_populates="children", remote_side="Category.id"
    )
    children: Mapped[List[Category]] = relationship(back_populates="parent")
    products: Mapped[List[Product]] = relationship(back_populates="category")
