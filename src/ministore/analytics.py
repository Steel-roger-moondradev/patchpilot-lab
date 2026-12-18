from datetime import datetime, timedelta


def orders_in_window(orders, start: datetime, end: datetime):
    return [o for o in orders if start <= o.created_at <= end]


def average_order_value(orders) -> float:
    if not orders:
        return 0.0
    values = [sum(line.unit_price * line.quantity for line in o.lines)
              for o in orders]
    return round(sum(values) / len(values), 2)


def recent_cutoff(days: int, now: datetime | None = None) -> datetime:
    now = now or datetime.utcnow()
    return now - timedelta(days=days)
