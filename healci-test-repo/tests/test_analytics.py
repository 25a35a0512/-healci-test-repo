from src.inventory.analytics import (
    calculate_restock_cost,
    find_low_stock_skus,
    index_by_sku,
    total_inventory_value,
)
from src.inventory.models import InventoryItem


def _sample_items():
    return [
        InventoryItem(sku="SKU-101", name="USB-C Hub", quantity=5, unit_cost=18.50, reorder_threshold=10),
        InventoryItem(sku="SKU-102", name="Mechanical Keyboard", quantity=30, unit_cost=65.00, reorder_threshold=10),
        InventoryItem(sku="SKU-103", name="Laptop Stand", quantity=10, unit_cost=24.00, reorder_threshold=10),
    ]


def test_total_inventory_value():
    items = _sample_items()
    assert total_inventory_value(items) == 2282.50


def test_total_inventory_value_empty():
    assert total_inventory_value([]) == 0.0


def test_find_low_stock_skus():
    items = _sample_items()
    assert find_low_stock_skus(items) == ["SKU-101", "SKU-103"]


def test_index_by_sku():
    items = _sample_items()
    indexed = index_by_sku(items)
    assert indexed["SKU-102"].name == "Mechanical Keyboard"


def test_calculate_restock_cost():
    items = _sample_items()
    # SKU-101 needs 20 * 18.50 = 370.00; SKU-103 needs 15 * 24.00 = 360.00 -> 730.00
    assert calculate_restock_cost(items, target_qty=25) == 730.00
