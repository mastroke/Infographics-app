"""Structure registry."""
from typing import Any, Dict, List
from .types import Structure

STRUCTURE_REGISTRY: Dict[str, Structure] = {}


def register_structure(type_name: str, structure: Structure):
    """Register a structure component."""
    STRUCTURE_REGISTRY[type_name] = structure


def get_structure(type_name: str) -> Dict[str, Any]:
    """Get a structure component by type."""
    return STRUCTURE_REGISTRY.get(type_name)


def get_structures() -> List[str]:
    """Get list of all registered structure types."""
    return list(STRUCTURE_REGISTRY.keys())

