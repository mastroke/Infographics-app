"""Design type definitions."""
from typing import Any, Callable, Dict, List, Optional, Union, TypedDict

# Component type (function that returns SVG elements)
ComponentType = Callable[..., Any]


class DesignOptions(TypedDict, total=False):
    """Design configuration options."""
    structure: Optional[Union[str, Dict[str, Any]]]  # string type or {type: str, ...props}
    title: Optional[Union[str, Dict[str, Any]]]
    item: Optional[Union[str, Dict[str, Any]]]
    items: Optional[List[Union[str, Dict[str, Any]]]]


class ParsedDesignsOptions(TypedDict):
    """Parsed design options."""
    structure: Dict[str, Any]  # {component: ComponentType, props: {...}, ...}
    title: Dict[str, Any]  # {component: ComponentType | None}
    item: Dict[str, Any]  # {component: ComponentType, ...}
    items: List[Dict[str, Any]]  # List of {component: ComponentType, ...}

