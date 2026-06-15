"""Title component."""
from typing import Any, Dict, Optional
from ...svg import Group, Text


def Title(props: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Default title component."""
    props = props or {}
    
    data = props.get('data', {})
    title_text = data.get('title', '')
    theme_colors = props.get('themeColors', {})
    
    if not title_text:
        return Group({'children': []})
    
    color_text = theme_colors.get('color_text', '#262626')
    font_size = props.get('fontSize', 24)
    font_weight = props.get('fontWeight', 'bold')
    
    return Group({
        'children': [
            Text({
                'x': 0,
                'y': 0,
                'fontSize': font_size,
                'fontWeight': font_weight,
                'fill': color_text,
                'children': title_text,
            })
        ]
    })

