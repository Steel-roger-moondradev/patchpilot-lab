from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Product:
    id: str
    name: str
    price: float
    stock: int
    active: bool = True


@dataclass
class OrderLine:
    product_id: str
    quantity: int
    unit_price: float


@dataclass
class Order:
    id: str
    customer_id: str
    lines: list[OrderLine]
    status: str = "pending"
    created_at: datetime = field(default_factory=datetime.utcnow)
    discount_code: Optional[str] = None
