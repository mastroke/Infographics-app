"""ViewBox utility functions."""
from typing import Dict, Optional
from lxml import etree


def get_view_box(svg: etree.Element) -> Dict[str, float]:
    """Get viewBox from SVG element."""
    view_box_str = svg.get('viewBox', '')
    if not view_box_str:
        # Try to get from width/height
        width = svg.get('width', '0')
        height = svg.get('height', '0')
        try:
            return {
                'x': 0,
                'y': 0,
                'width': float(width),
                'height': float(height)
            }
        except:
            return {'x': 0, 'y': 0, 'width': 0, 'height': 0}
    
    parts = view_box_str.split()
    if len(parts) >= 4:
        try:
            return {
                'x': float(parts[0]),
                'y': float(parts[1]),
                'width': float(parts[2]),
                'height': float(parts[3])
            }
        except:
            pass
    
    return {'x': 0, 'y': 0, 'width': 0, 'height': 0}

