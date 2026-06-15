"""Infographic library - Python port of AntV Infographic."""
from .runtime.infographic import Infographic
from .options import parse_options, InfographicOptions, ParsedInfographicOptions
from .templates import register_template, get_template, get_templates
from .themes import register_theme, get_theme, get_themes, generate_theme_colors
from .svg import render_svg, Group, Rect, Text, Path, Polygon, Ellipse

__version__ = '0.1.2'

__all__ = [
    'Infographic',
    'parse_options',
    'InfographicOptions',
    'ParsedInfographicOptions',
    'register_template',
    'get_template',
    'get_templates',
    'register_theme',
    'get_theme',
    'get_themes',
    'generate_theme_colors',
    'render_svg',
    'Group',
    'Rect',
    'Text',
    'Path',
    'Polygon',
    'Ellipse',
]

