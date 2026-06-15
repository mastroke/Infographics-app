"""Renderer type definitions."""
from typing import Any, Callable, Dict, List, Optional, Union, TypedDict


# Palette type
Palette = Union[
    str,
    List[str],
    Callable[[float, int, int], str]  # (ratio, index, count) -> color
]


# Text alignment types
TextHorizontalAlign = Union["LEFT", "CENTER", "RIGHT"]
TextVerticalAlign = Union["TOP", "MIDDLE", "BOTTOM"]
TextAlignment = tuple[TextHorizontalAlign, TextVerticalAlign]


# Stylize types
class RoughConfig(TypedDict, total=False):
    """Rough.js style configuration."""
    type: str  # 'rough'
    roughness: Optional[float]
    bowing: Optional[float]
    fill_weight: Optional[float]
    hachure_gap: Optional[float]


class PatternStyle(TypedDict, total=False):
    """Pattern style configuration."""
    background_color: Optional[str]
    foreground_color: Optional[str]
    scale: Optional[float]


class PatternConfig(PatternStyle):
    """Pattern configuration."""
    type: str  # 'pattern'
    pattern: str


GradientColor = Union[str, Dict[str, str]]  # str or {color: str, offset: str}


class LinearGradient(TypedDict, total=False):
    """Linear gradient configuration."""
    type: str  # 'linear-gradient'
    colors: Optional[Union[List[str], List[Dict[str, str]]]]
    angle: Optional[float]  # 0-360 degrees


class RadialGradient(TypedDict, total=False):
    """Radial gradient configuration."""
    type: str  # 'radial-gradient'
    colors: Optional[Union[List[str], List[Dict[str, str]]]]


StylizeConfig = Union[RoughConfig, PatternConfig, LinearGradient, RadialGradient]

