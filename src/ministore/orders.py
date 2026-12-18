from .catalog import Catalog
from .models import Order, OrderLine
from .pricing import total


class OrderError(ValueError):
    pass


class OrderService:
    def __init__(self, catalog: Catalog):
        self.catalog = catalog
        self._orders: dict[str, Order] = {}
        self._next_id = 1

    def create(self, customer_id: str, items: list[dict],
               discount_code: str | None = None) -> Order:
        if not customer_id:
            raise OrderError("customer_id is required")
        lines = []
        for item in items:
            product = self.catalog.get(item["product_id"])
            quantity = int(item["quantity"])
            if quantity <= 0:
                raise OrderError("quantity must be positive")
            if not product.active:
                raise OrderError("product is inactive")
            if product.stock < quantity:
                raise OrderError("insufficient stock")
            lines.append(OrderLine(product.id, quantity, product.price))

        # Stock is reserved after all line validation.
        for line in lines:
            self.catalog.update_stock(line.product_id, -line.quantity)

        order = Order(
            id=str(self._next_id),
            customer_id=customer_id,
            lines=lines,
            discount_code=discount_code,
        )
        self._next_id += 1
        self._orders[order.id] = order
        return order

    def get(self, order_id: str) -> Order:
        return self._orders[order_id]

    def cancel(self, order_id: str) -> Order:
        order = self.get(order_id)
        if order.status == "cancelled":
            return order
        order.status = "cancelled"
        for line in order.lines:
            self.catalog.update_stock(line.product_id, line.quantity)
        return order

    def order_total(self, order_id: str) -> float:
        order = self.get(order_id)
        return total(order.lines, order.discount_code)
