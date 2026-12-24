"""Logging configuration shared by all modules."""

import logging


def configure_logging(level: str) -> None:
    """Respect existing server/test handlers and configure application verbosity."""
    logging.basicConfig(format="%(asctime)s %(levelname)s %(name)s %(message)s")
    logging.getLogger("app").setLevel(level)
