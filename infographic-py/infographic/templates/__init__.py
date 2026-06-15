"""Template system."""
from .registry import register_template, get_template, get_templates
from .types import TemplateOptions, ParsedTemplateOptions
from . import built_in  # Auto-register built-in templates

__all__ = [
    'register_template',
    'get_template',
    'get_templates',
    'TemplateOptions',
    'ParsedTemplateOptions',
]

