"""Item registry."""
from typing import Any, Dict, List
from .types import Item

ITEM_REGISTRY: Dict[str, Item] = {}


def register_item(type_name: str, item: Item):
    """Register an item component."""
    ITEM_REGISTRY[type_name] = item


def get_item(type_name: str) -> Dict[str, Any]:
    """Get an item component by type."""
    return ITEM_REGISTRY.get(type_name)


def get_items() -> List[str]:
    """Get list of all registered item types."""
    return list(ITEM_REGISTRY.keys())

