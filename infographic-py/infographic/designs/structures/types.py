"""Structure type definitions."""
from typing import Any, Callable, Dict, Optional, TypedDict

# Structure component type
StructureComponent = Callable[..., Any]


class StructureOptions(TypedDict, total=False):
    """Structure configuration options."""
    pass  # Structure-specific options


class Structure(TypedDict, total=False):
    """Structure definition."""
    component: StructureComponent
    options: Optional[Dict[str, Any]]

