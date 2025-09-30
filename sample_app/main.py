"""Small command line demo for the sample inventory package."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from .inventory import Inventory, Product, build_sample_inventory


def _parse_products(path: Path) -> Iterable[Product]:
    """Yield products defined in a simple CSV file."""

    if not path.exists():
        raise FileNotFoundError(f"Cannot load products, missing file: {path}")

    for raw_line in path.read_text().splitlines():
        if not raw_line or raw_line.startswith("#"):
            continue
        name, category, price, stock = [part.strip() for part in raw_line.split(",")]
        yield Product(name=name, category=category, price=float(price), stock=int(stock))


def build_inventory_from_csv(csv_path: Path) -> Inventory:
    """Create an inventory instance from a CSV file."""

    inventory = Inventory()
    for product in _parse_products(csv_path):
        inventory.add_product(product)
    return inventory


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Inspect a sample inventory")
    parser.add_argument(
        "--csv",
        type=Path,
        metavar="PATH",
        help="optional CSV file with products to load",
    )
    parser.add_argument(
        "--category",
        metavar="NAME",
        help="filter the output by category",
    )
    parser.add_argument(
        "--export",
        type=Path,
        metavar="PATH",
        help="write the resulting inventory to JSON",
    )
    args = parser.parse_args(argv)

    inventory = build_inventory_from_csv(args.csv) if args.csv else build_sample_inventory()

    products = inventory.filter_by_category(args.category) if args.category else inventory.as_list()

    if not products:
        print("no products match the criteria")
    else:
        for product in products:
            print(f"{product.name:15} {product.category:12} $ {product.price:6.2f} x {product.stock:3}")
        print("-" * 40)
        print(f"Total value: $ {inventory.total_value():.2f}")

    if args.export:
        args.export.write_text(inventory.to_json(indent=2))
        print(f"Inventory exported to {args.export}")


if __name__ == "__main__":  # pragma: no cover
    main()
