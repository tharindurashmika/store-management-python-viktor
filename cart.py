from __future__ import annotations
from typing import List
from products import Product


class ShoppingCart:
    def __init__(self) -> None:
        self.items: List[Product] = []

    def add(self, product: Product) -> None:
        self.items.append(product)

    def remove(self, product_id: str) -> None:
        self.items = [p for p in self.items if p.id != product_id]

    def total_price(self) -> float:
        return sum(item.get_price() for item in self.items)

    def total_weight(self) -> float:
        return sum(item.weight_kg for item in self.items)

    def list_items(self) -> List[Product]:
        return self.items.copy()
