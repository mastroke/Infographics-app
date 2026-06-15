"""Item type definitions."""
from typing import Any, Callable, Dict, Optional, TypedDict

# Item component type
ItemComponent = Callable[..., Any]


class ItemOptions(TypedDict, total=False):
    """Item configuration options."""
    pass  # Item-specific options


class Item(TypedDict, total=False):
    """Item definition."""
    component: ItemComponent
    options: Optional[Dict[str, Any]]

