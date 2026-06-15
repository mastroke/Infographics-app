"""Color utility functions."""
from typing import Optional
try:
    from culori import parse, wcag_luminance
except ImportError:
    # Fallback if culori is not available
    def parse(color: str):
        # Simple RGB hex parser
        if color.startswith('#'):
            hex_color = color[1:]
            if len(hex_color) == 3:
                hex_color = ''.join(c * 2 for c in hex_color)
            try:
                r = int(hex_color[0:2], 16) / 255.0
                g = int(hex_color[2:4], 16) / 255.0
                b = int(hex_color[4:6], 16) / 255.0
                return {'r': r, 'g': g, 'b': b, 'mode': 'rgb'}
            except:
                return None
        return None
    
    def wcag_luminance(color):
        if not color:
            return 0
        r = color.get('r', 0)
        g = color.get('g', 0)
        b = color.get('b', 0)
        # WCAG luminance formula
        def to_linear(c):
            if c <= 0.03928:
                return c / 12.92
            return ((c + 0.055) / 1.055) ** 2.4
        r_lin = to_linear(r)
        g_lin = to_linear(g)
        b_lin = to_linear(b)
        return 0.2126 * r_lin + 0.7152 * g_lin + 0.0722 * b_lin


def has_color(fill: Optional[str]) -> bool:
    """Check if fill has a valid color value."""
    if not fill:
        return False
    
    normalized_fill = fill.strip().lower()
    if normalized_fill in ('none', 'transparent', ''):
        return False
    
    return True


def is_dark_color(color: str) -> bool:
    """Check if a color is dark (luminance < 0.5)."""
    c = parse(color)
    if not c:
        return False
    
    luminance = wcag_luminance(c)
    return luminance < 0.5

