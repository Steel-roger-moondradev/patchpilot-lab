from .models import OrderLine

DISCOUNTS = {"SAVE10": 0.10, "SAVE20": 0.20}


def subtotal(lines: list[OrderLine]) -> float:
    return round(sum(line.unit_price * line.quantity for line in lines), 2)


def apply_discount(amount: float, code: str | None) -> float:
    if not code:
        return amount
    rate = DISCOUNTS.get(code.upper(), 0)
    return round(amount * (1 - rate), 2)


def calculate_tax(amount: float, rate: float = 0.18) -> float:
    return round(amount * rate, 2)


def total(lines: list[OrderLine], discount_code: str | None = None,
          tax_rate: float = 0.18) -> float:
    before_tax = apply_discount(subtotal(lines), discount_code)
    return round(before_tax + calculate_tax(before_tax, tax_rate), 2)
