"""Theme type definitions."""
from typing import Any, Callable, Dict, List, Optional, Union, TypedDict
from ..renderer.types import Palette, StylizeConfig
from ..types import ShapeAttributes, TextAttributes, IconAttributes


DynamicAttribute = Union[Any, Callable[[Any, Any], Any]]


class ThemeSeed(TypedDict, total=False):
    """Theme seed for color generation."""
    color_primary: str
    color_bg: Optional[str]
    is_dark_mode: Optional[bool]


class ThemeColors(TypedDict):
    """Generated theme colors."""
    color_primary: str
    color_primary_bg: str
    color_primary_text: str
    color_text: str
    color_text_secondary: str
    color_white: str
    color_bg: str
    color_bg_elevated: str
    is_dark_mode: bool


class ThemeConfig(TypedDict, total=False):
    """Theme configuration."""
    color_bg: Optional[str]
    color_primary: Optional[str]
    base: Optional[Dict[str, Any]]
    palette: Optional[Palette]
    title: Optional[TextAttributes]
    desc: Optional[TextAttributes]
    shape: Optional[TextAttributes]
    item: Optional[Dict[str, Any]]
    stylize: Optional[StylizeConfig]
    elements: Optional[Dict[str, Union[ShapeAttributes, TextAttributes]]]

