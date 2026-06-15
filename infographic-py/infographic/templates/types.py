"""Template type definitions."""
from typing import Any, Dict, Optional
from ..options.types import InfographicOptions, ParsedInfographicOptions


class TemplateOptions(TypedDict, total=False):
    """Template configuration options."""
    # Omit container, template, data from InfographicOptions
    width: Optional[Any]
    height: Optional[Any]
    padding: Optional[Any]
    design: Optional[Any]
    theme: Optional[str]
    theme_config: Optional[Any]
    svg: Optional[Any]


class ParsedTemplateOptions(TypedDict, total=False):
    """Parsed template options."""
    # Omit container, template, data from ParsedInfographicOptions
    width: Optional[Any]
    height: Optional[Any]
    padding: Optional[Any]
    view_box: Optional[str]
    design: Optional[Any]
    theme: Optional[str]
    theme_config: Optional[Any]
    svg: Optional[Any]

