from hmac import compare_digest

from fastapi import Header, HTTPException

from .config import GAZETTE_WRITE_KEY, ON_RENDER, OPERATOR_KEY


def _require_key(provided: str, expected: str) -> None:
    if not expected and not ON_RENDER:
        return
    if not expected or not compare_digest(provided.encode("utf-8"), expected.encode("utf-8")):
        raise HTTPException(status_code=401, detail="A valid access key is required.")


def require_operator(x_operator_key: str = Header(default="")) -> None:
    _require_key(x_operator_key, OPERATOR_KEY)


def require_gazette_writer(x_gazette_key: str = Header(default="")) -> None:
    _require_key(x_gazette_key, GAZETTE_WRITE_KEY)
