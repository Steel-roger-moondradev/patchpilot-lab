from datetime import datetime


def normalize_email(email: str) -> str:
    return email.strip().lower()


def is_valid_email(email: str) -> bool:
    normalized = normalize_email(email)
    return "@" in normalized and "." in normalized.split("@")[-1]


def parse_iso_date(value: str) -> datetime:
    return datetime.strptime(value, "%Y-%m-%d")


def validate_quantity(value) -> int:
    quantity = int(value)
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    return quantity
