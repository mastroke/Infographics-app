"""Options type definitions."""
from typing import Any, Dict, List, Optional, Union, TypedDict
from ..types import Data, Padding, SVGOptions, ThemeConfig
from ..designs.types import DesignOptions, ParsedDesignsOptions


class InfographicOptions(TypedDict, total=False):
    """Options for creating an infographic."""
    container: Optional[Union[str, Any]]  # string selector or element-like object
    width: Optional[Union[int, float, str]]
    height: Optional[Union[int, float, str]]
    padding: Optional[Padding]
    template: Optional[str]
    design: Optional[DesignOptions]
    data: Data
    theme: Optional[str]
    theme_config: Optional[ThemeConfig]
    svg: Optional[SVGOptions]


class ParsedInfographicOptions(TypedDict, total=False):
    """Parsed infographic options."""
    container: Any  # Element-like object
    width: Optional[Union[int, float, str]]
    height: Optional[Union[int, float, str]]
    padding: Optional[Padding]
    view_box: Optional[str]
    template: Optional[str]
    design: ParsedDesignsOptions
    data: Data
    theme: Optional[str]
    theme_config: ThemeConfig
    svg: Optional[SVGOptions]

