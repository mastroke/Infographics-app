"""Built-in themes."""
from .registry import register_theme


def register_built_in_themes():
    """Register all built-in themes."""
    register_theme('dark', {
        'color_bg': '#1F1F1F',
        'base': {
            'text': {
                'fill': '#fff',
            },
        },
    })
    
    register_theme('hand-drawn', {
        'base': {
            'text': {
                'font-family': '851tegakizatsu',
            },
        },
        'stylize': {
            'type': 'rough',
        },
    })


# Auto-register on import
register_built_in_themes()

