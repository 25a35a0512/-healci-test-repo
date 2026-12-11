from typing import Dict, List
from src.inventory.models import InventoryItem


def total_inventory_value(items: List[InventoryItem]) -> float:
    return round(sum(item.quantity * item.unit_cost for item in items), 2)


def find_low_stock_skus(items: List[InventoryItem]) -> List[str]:
    return [item.sku for item in items if item.quantity <= item.reorder_threshold]


def index_by_sku(items: List[InventoryItem]) -> Dict[str, InventoryItem]:
    return {item.sku: item for item in items}


def calculate_restock_cost(items: List[InventoryItem], target_qty: int = 25) -> float:
    total = 0.0
    for item in items:
        if item.quantity < target_qty:
            needed = target_qty - item.quantity
            # Intentional cross-file bug: InventoryItem defines `unit_cost`, not `cost`
            total += needed * item.cost
    return round(total, 2)
