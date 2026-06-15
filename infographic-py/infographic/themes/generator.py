"""Theme color generator."""
from typing import Dict
from .types import ThemeColors, ThemeSeed
from ..utils.color import is_dark_color
try:
    from culori import parse, format_hex, format_hex8, oklch, wcag_contrast
    CULORI_AVAILABLE = True
except ImportError:
    CULORI_AVAILABLE = False
    # Fallback implementations
    def parse(color: str):
        return color
    def format_hex(color):
        if isinstance(color, str):
            return color
        return '#000000'
    def format_hex8(color):
        if isinstance(color, str):
            return color
        return '#00000000'
    def oklch(color):
        return color
    def wcag_contrast(c1, c2):
        return 4.5  # Default contrast


def generate_theme_colors(seed: ThemeSeed) -> ThemeColors:
    """Generate theme colors from seed."""
    color_primary = seed.get('color_primary', '#FF356A')
    color_bg = seed.get('color_bg', '#ffffff')
    is_dark_mode = seed.get('is_dark_mode', False)
    
    if not CULORI_AVAILABLE:
        # Simple fallback
        return {
            'color_primary': color_primary,
            'color_primary_bg': color_primary + '1A' if len(color_primary) == 7 else color_primary,
            'color_primary_text': '#ffffff' if is_dark_mode else '#000000',
            'color_text': '#ffffff' if is_dark_mode else '#262626',
            'color_text_secondary': '#cccccc' if is_dark_mode else '#8c8c8c',
            'color_white': '#ffffff',
            'color_bg': color_bg,
            'color_bg_elevated': '#1f1f1f' if is_dark_mode else '#ffffff',
            'is_dark_mode': is_dark_mode,
        }
    
    try:
        pc = parse(color_primary)
        bg = parse(color_bg)
        base_theme = _create_base_theme(primary_color=pc, bg_color=bg)
        
        return _add_derived_colors(
            base_theme,
            primary_color=pc,
            bg_color=bg,
            is_dark_mode=is_dark_mode
        )
    except Exception:
        # Fallback on error
        return {
            'color_primary': color_primary,
            'color_primary_bg': color_primary + '1A' if len(color_primary) == 7 else color_primary,
            'color_primary_text': '#ffffff' if is_dark_mode else '#000000',
            'color_text': '#ffffff' if is_dark_mode else '#262626',
            'color_text_secondary': '#cccccc' if is_dark_mode else '#8c8c8c',
            'color_white': '#ffffff',
            'color_bg': color_bg,
            'color_bg_elevated': '#1f1f1f' if is_dark_mode else '#ffffff',
            'is_dark_mode': is_dark_mode,
        }


def _generate_primary_bg(primary_color, is_dark_mode: bool) -> str:
    """Generate primary background color."""
    if not CULORI_AVAILABLE:
        alpha = '20' if is_dark_mode else '10'
        if isinstance(primary_color, str) and len(primary_color) == 7:
            return primary_color + alpha
        return primary_color
    
    try:
        return format_hex8({**primary_color, 'alpha': 0.2 if is_dark_mode else 0.1}) or '#ffffff'
    except:
        return '#ffffff'


def _generate_text_color(bg_color, is_dark_mode: bool) -> str:
    """Generate text color based on background."""
    if is_dark_mode:
        return '#ffffff'
    
    if not CULORI_AVAILABLE:
        return '#262626'
    
    try:
        dark_text = parse('#262626')
        contrast = wcag_contrast(dark_text, bg_color)
        return format_hex(dark_text) if contrast >= 7 else '#000000'
    except:
        return '#262626'


def _generate_secondary_text_color(color_text: str) -> str:
    """Generate secondary text color."""
    if not CULORI_AVAILABLE:
        return '#8c8c8c'
    
    try:
        parsed = oklch(parse(color_text))
        if isinstance(parsed, dict) and 'l' in parsed:
            lighter = {**parsed, 'l': min(1, parsed['l'] + 0.2)}
            return format_hex(lighter)
    except:
        pass
    return '#8c8c8c'


def _generate_primary_text_color(color_primary_bg: str, is_dark_mode: bool) -> str:
    """Generate primary text color."""
    if not CULORI_AVAILABLE:
        return '#ffffff' if is_dark_mode else '#000000'
    
    try:
        bg = parse(color_primary_bg)
        dark_text = parse('#262626')
        light_text = parse('#ffffff')
        
        dark_contrast = wcag_contrast(dark_text, bg)
        light_contrast = wcag_contrast(light_text, bg)
        
        if light_contrast >= 3.0:
            return format_hex(light_text)
        
        if dark_contrast >= 4.5:
            return format_hex(dark_text)
        
        return '#ffffff' if is_dark_mode else '#ffffff'
    except:
        return '#ffffff' if is_dark_mode else '#000000'


def _generate_elevated_bg(bg_color, is_dark_mode: bool) -> str:
    """Generate elevated background color."""
    if not CULORI_AVAILABLE:
        return '#1f1f1f' if is_dark_mode else '#ffffff'
    
    try:
        parsed = oklch(bg_color)
        if isinstance(parsed, dict) and 'l' in parsed:
            if is_dark_mode:
                lightened = {**parsed, 'l': min(1, parsed['l'] + 0.1)}
                return _safe_format_hex(lightened, '#1f1f1f')
            else:
                if parsed['l'] > 0.95:
                    return '#ffffff'
                else:
                    lightened = {**parsed, 'l': min(1, parsed['l'] + 0.05)}
                    return _safe_format_hex(lightened, '#ffffff')
    except:
        pass
    
    return '#1f1f1f' if is_dark_mode else '#ffffff'


def _create_base_theme(primary_color, bg_color) -> Dict[str, str]:
    """Create base theme colors."""
    return {
        'color_primary': _safe_format_hex(primary_color, '#FF356A'),
        'color_bg': _safe_format_hex(bg_color, '#ffffff'),
        'color_white': '#ffffff',
    }


def _add_derived_colors(
    base_theme: Dict[str, str],
    primary_color,
    bg_color,
    is_dark_mode: bool
) -> ThemeColors:
    """Add derived colors to base theme."""
    text_color = _generate_text_color(bg_color, is_dark_mode)
    color_primary_bg = _generate_primary_bg(primary_color, is_dark_mode)
    
    return {
        **base_theme,
        'is_dark_mode': is_dark_mode,
        'color_primary_bg': color_primary_bg,
        'color_text': text_color,
        'color_text_secondary': _generate_secondary_text_color(text_color),
        'color_primary_text': _generate_primary_text_color(color_primary_bg, is_dark_mode),
        'color_bg_elevated': _generate_elevated_bg(bg_color, is_dark_mode),
    }


def _safe_format_hex(color, fallback: str = '#000000') -> str:
    """Safely format color to hex."""
    if not CULORI_AVAILABLE:
        if isinstance(color, str):
            return color
        return fallback
    
    try:
        result = format_hex(color)
        return result if result else fallback
    except:
        return fallback

