"""Type definitions for the infographic library."""
from typing import Any, Dict, List, Optional, Union, TypedDict, Callable
from dataclasses import dataclass


# Padding types
Padding = Union[int, List[int]]
ParsedPadding = tuple[int, int, int, int]


# Font types
FontWeightName = Union[
    "thin", "extralight", "light", "regular", "medium",
    "semibold", "bold", "extrabold", "black", "extrablack"
]


@dataclass
class Font:
    font_family: str
    name: str
    base_url: str
    font_weight: Dict[FontWeightName, Optional[str]]


# Resource types
ImageResource = Union[
    str,
    Dict[str, Any]  # {resource: str, color?: str, clipContent?: bool, preserveAspectRatio?: str}
]


# Data types
class ItemDatum(TypedDict, total=False):
    icon: Optional[Union[str, Dict[str, Any]]]
    label: Optional[str]
    desc: Optional[str]
    value: Optional[float]
    illus: Optional[Union[str, Dict[str, Any]]]
    children: Optional[List["ItemDatum"]]


class Data(TypedDict, total=False):
    title: Optional[str]
    desc: Optional[str]
    items: List[ItemDatum]
    illus: Optional[Dict[str, Union[str, Dict[str, Any]]]]


# Attribute types
NumericalValue = Union[int, float, str, None]
TextualValue = Optional[str]


class BaseAttributes(TypedDict, total=False):
    opacity: NumericalValue
    fill: TextualValue
    fill_opacity: NumericalValue
    stroke: TextualValue
    stroke_opacity: NumericalValue


class IconAttributes(TypedDict, total=False):
    id: NumericalValue
    class_: NumericalValue
    x: NumericalValue
    y: NumericalValue
    width: NumericalValue
    height: NumericalValue
    href: NumericalValue
    fill: NumericalValue
    fill_opacity: NumericalValue
    opacity: NumericalValue


class TextAttributes(TypedDict, total=False):
    id: NumericalValue
    class_: NumericalValue
    x: NumericalValue
    y: NumericalValue
    width: NumericalValue
    height: NumericalValue
    text_alignment: TextualValue
    font_family: TextualValue
    font_size: NumericalValue
    font_weight: NumericalValue
    font_style: NumericalValue
    font_variant: TextualValue
    letter_spacing: NumericalValue
    line_height: NumericalValue
    fill: NumericalValue
    stroke: NumericalValue
    stroke_width: NumericalValue
    text_anchor: NumericalValue
    dominant_baseline: NumericalValue


class ShapeAttributes(TypedDict, total=False):
    opacity: NumericalValue
    fill: TextualValue
    fill_opacity: NumericalValue
    fill_rule: Optional[Union["nonzero", "evenodd", "inherit"]]
    stroke: TextualValue
    stroke_width: NumericalValue
    stroke_linecap: NumericalValue
    stroke_linejoin: NumericalValue
    stroke_dasharray: NumericalValue
    stroke_dashoffset: NumericalValue
    stroke_opacity: NumericalValue


class IllusAttributes(TypedDict):
    x: NumericalValue
    y: NumericalValue
    width: NumericalValue
    height: NumericalValue
    clip_path: Optional[TextualValue]


# SVG Options
class SVGOptions(TypedDict, total=False):
    style: Optional[Dict[str, Union[str, int, float]]]
    attributes: Optional[Dict[str, Union[str, int, float, bool]]]
    id: Optional[str]
    class_name: Optional[str]


# Renderer types
Palette = Union[
    str,
    List[str],
    Callable[[float, int, int], str]  # (ratio, index, count) -> color
]


TextHorizontalAlign = Union["LEFT", "CENTER", "RIGHT"]
TextVerticalAlign = Union["TOP", "MIDDLE", "BOTTOM"]
TextAlignment = tuple[TextHorizontalAlign, TextVerticalAlign]


# Stylize types
class RoughConfig(TypedDict, total=False):
    type: str  # 'rough'
    roughness: Optional[float]
    bowing: Optional[float]
    fill_weight: Optional[float]
    hachure_gap: Optional[float]


class PatternStyle(TypedDict, total=False):
    background_color: Optional[str]
    foreground_color: Optional[str]
    scale: Optional[float]


class PatternConfig(PatternStyle):
    type: str  # 'pattern'
    pattern: str


GradientColor = Union[str, Dict[str, str]]  # str or {color: str, offset: str}


class LinearGradient(TypedDict, total=False):
    type: str  # 'linear-gradient'
    colors: Optional[Union[List[str], List[Dict[str, str]]]]
    angle: Optional[float]  # 0-360 degrees


class RadialGradient(TypedDict, total=False):
    type: str  # 'radial-gradient'
    colors: Optional[Union[List[str], List[Dict[str, str]]]]


StylizeConfig = Union[RoughConfig, PatternConfig, LinearGradient, RadialGradient]


# Theme types
class ThemeSeed(TypedDict, total=False):
    color_primary: str
    color_bg: Optional[str]
    is_dark_mode: Optional[bool]


class ThemeColors(TypedDict):
    color_primary: str
    color_primary_bg: str
    color_primary_text: str
    color_text: str
    color_text_secondary: str
    color_white: str
    color_bg: str
    color_bg_elevated: str
    is_dark_mode: bool


DynamicAttribute = Union[Any, Callable[[Any, Any], Any]]  # value or (value, node) -> value


class ThemeConfig(TypedDict, total=False):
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


# Component types (for JSX replacement)
ComponentType = Callable[..., Any]
WithChildren = Dict[str, Any]  # Will be extended with children

