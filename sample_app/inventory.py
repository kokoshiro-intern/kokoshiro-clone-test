"""Tools for managing a tiny in-memory inventory.

This module is intentionally small so it is easy to tweak while practising Git.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Dict, Iterable, List


@dataclass(order=True)
class Product:
    """Represents a stock keeping unit."""

    name: str
    category: str
    price: float
    stock: int = field(default=0)

    def value(self) -> float:
        """Return the total value of the stock for this product."""

        return round(self.price * self.stock, 2)


class Inventory:
    """Tiny inventory with helpers to practise updates."""

    def __init__(self) -> None:
        self._items: Dict[str, Product] = {}

    def add_product(self, product: Product) -> None:
        """Add a product or merge with the existing one sharing the name."""

        if product.name in self._items:
            existing = self._items[product.name]
            if existing.category != product.category:
                raise ValueError("Category mismatch for existing product")
            existing.stock += product.stock
            existing.price = product.price
            return
        self._items[product.name] = Product(**vars(product))

    def remove_product(self, name: str) -> Product:
        """Remove a product and return it."""

        try:
            return self._items.pop(name)
        except KeyError as exc:
            raise KeyError(f"Unknown product: {name}") from exc

    def total_value(self) -> float:
        """Return the total value of all inventory."""

        return round(sum(item.value() for item in self._items.values()), 2)

    def filter_by_category(self, category: str) -> List[Product]:
        """Return all products within the given category."""

        return sorted(
            (item for item in self._items.values() if item.category == category),
            key=lambda product: product.name,
        )

    def as_list(self) -> List[Product]:
        """Return a snapshot of products sorted by name."""

        return sorted(self._items.values(), key=lambda product: product.name)

    def to_json(self, *, indent: int = 2) -> str:
        """Serialize the inventory contents to JSON."""

        serializable = [vars(item) for item in self.as_list()]
        return json.dumps(serializable, indent=indent)

    @classmethod
    def from_products(cls, products: Iterable[Product]) -> "Inventory":
        """Create an inventory from an iterable of products."""

        inventory = cls()
        for product in products:
            inventory.add_product(product)
        return inventory

    @classmethod
    def from_json(cls, raw: str) -> "Inventory":
        """Load an inventory from the JSON produced by ``to_json``."""

        payload = json.loads(raw)
        products = [Product(**entry) for entry in payload]
        return cls.from_products(products)


def build_sample_inventory() -> Inventory:
    """Return an inventory seeded with sample items for quick demos."""

    sample_products = [
        Product(name="Notebook", category="Stationery", price=4.5, stock=12),
        Product(name="Pencil", category="Stationery", price=0.8, stock=50),
        Product(name="Coffee Beans", category="Grocery", price=12.5, stock=8),
        Product(name="Tea Bags", category="Grocery", price=6.75, stock=14),
    ]
    return Inventory.from_products(sample_products)
