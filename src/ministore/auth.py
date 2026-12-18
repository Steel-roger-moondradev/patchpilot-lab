import hashlib
import hmac


def hash_token(token: str, secret: str) -> str:
    return hashlib.sha256((secret + token).encode("utf-8")).hexdigest()


def verify_token(token: str, expected_hash: str, secret: str) -> bool:
    return hash_token(token, secret) == expected_hash


def has_role(user: dict, required_role: str) -> bool:
    return required_role in user.get("roles", [])
