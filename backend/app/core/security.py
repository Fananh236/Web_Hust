"""Browser origin policy shared by application settings and middleware."""

from pydantic import AnyHttpUrl


def validate_origin(origin: str) -> str:
    """Require an explicit HTTP(S) origin without paths, credentials or wildcards."""
    url = AnyHttpUrl(origin)
    if (
        "*" in origin
        or url.username is not None
        or url.password is not None
        or url.path not in ("", "/")
        or url.query is not None
        or url.fragment is not None
    ):
        raise ValueError("CORS requires a specific origin such as https://shop.example")
    return str(url).rstrip("/")
