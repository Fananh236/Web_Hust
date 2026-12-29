"""Shared SQLAlchemy declarative base."""

from sqlalchemy.orm import DeclarativeBase

# pylint: disable=too-few-public-methods


class Base(DeclarativeBase):
    """Base class for all persisted models."""
