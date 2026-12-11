from dataclasses import dataclass


@dataclass
class InventoryItem:
    sku: str
    name: str
    quantity: int
    unit_cost: float
    reorder_threshold: int = 10
