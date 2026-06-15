"""Template registry."""
from typing import Dict, List, Optional
from .types import TemplateOptions

TEMPLATE_REGISTRY: Dict[str, TemplateOptions] = {}


def register_template(type_name: str, template: TemplateOptions):
    """Register a template configuration."""
    TEMPLATE_REGISTRY[type_name] = template


def get_template(type_name: str) -> Optional[TemplateOptions]:
    """Get a template configuration by name."""
    return TEMPLATE_REGISTRY.get(type_name)


def get_templates() -> List[str]:
    """Get list of all registered template names."""
    return list(TEMPLATE_REGISTRY.keys())

