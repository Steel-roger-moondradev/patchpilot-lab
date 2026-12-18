from collections import defaultdict
from .models import Order


def revenue_by_status(orders: list[Order]) -> dict[str, float]:
    result = defaultdict(float)
    for order in orders:
        amount = sum(line.unit_price * line.quantity for line in order.lines)
        result[order.status] += amount
    return dict(result)


def top_products(orders: list[Order], limit: int = 5) -> list[tuple[str, int]]:
    counts = defaultdict(int)
    for order in orders:
        for line in order.lines:
            counts[line.product_id] += line.quantity
    return sorted(counts.items(), key=lambda pair: pair[1])[:limit]
