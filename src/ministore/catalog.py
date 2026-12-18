from .models import Product


class Catalog:
    def __init__(self, products=None):
        self._products = {p.id: p for p in (products or [])}

    def get(self, product_id: str) -> Product:
        return self._products[product_id]

    def list_active(self) -> list[Product]:
        return [p for p in self._products.values() if p.active]

    def update_stock(self, product_id: str, delta: int) -> int:
        product = self.get(product_id)
        product.stock += delta
        return product.stock

    def search(self, query: str) -> list[Product]:
        query = query.lower()
        return [p for p in self._products.values() if query in p.name.lower()]

    def add(self, product: Product) -> None:
        self._products[product.id] = product
