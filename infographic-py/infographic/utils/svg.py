"""SVG utility functions."""
from typing import Any, Dict, List, Optional
from lxml import etree


def parse_svg(svg_string: str):
    """Parse SVG string to ElementTree element."""
    try:
        root = etree.fromstring(svg_string.encode('utf-8'))
        return root
    except Exception as e:
        raise ValueError(f'Invalid SVG string: {e}')


def set_attributes(element: etree.Element, attrs: Dict[str, Any]):
    """Set attributes on an SVG element."""
    for key, value in attrs.items():
        if value is None:
            element.attrib.pop(key, None)
        else:
            element.set(key, str(value))


def get_attributes(
    element: etree.Element,
    attrs: List[str],
    ignore_empty: bool = True
) -> Dict[str, Optional[str]]:
    """Get attributes from an SVG element."""
    result = {}
    for attr in attrs:
        value = element.get(attr)
        if not ignore_empty or (value is not None and value != ''):
            result[attr] = value
    return result


def create_element(tag_name: str, attributes: Optional[Dict[str, Any]] = None):
    """Create an SVG element."""
    element = etree.Element(tag_name, nsmap={'': 'http://www.w3.org/2000/svg'})
    if attributes:
        set_attributes(element, attributes)
    return element

