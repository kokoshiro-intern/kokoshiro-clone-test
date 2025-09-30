import unittest

from sample_app.inventory import Inventory, Product, build_sample_inventory


class InventoryTests(unittest.TestCase):
    def test_add_product_merges_same_name(self) -> None:
        inventory = Inventory()
        inventory.add_product(Product("Notebook", "Stationery", 4.5, 12))
        inventory.add_product(Product("Notebook", "Stationery", 4.75, 3))

        product = inventory.as_list()[0]
        self.assertEqual(product.stock, 15)
        self.assertAlmostEqual(product.price, 4.75)

    def test_remove_product_errors_when_missing(self) -> None:
        inventory = build_sample_inventory()

        with self.assertRaises(KeyError):
            inventory.remove_product("Missing")

    def test_serialization_roundtrip(self) -> None:
        inventory = build_sample_inventory()
        raw = inventory.to_json(indent=0)

        restored = Inventory.from_json(raw)
        self.assertEqual([item.name for item in inventory.as_list()], [item.name for item in restored.as_list()])
        self.assertAlmostEqual(inventory.total_value(), restored.total_value())


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
