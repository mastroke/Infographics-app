"""SVG builder and renderer - converts element tree to SVG string."""
from typing import Any, Dict, List, Optional, Union
from .components import Fragment


def escape_html(text: str) -> str:
    """Escape HTML special characters."""
    html_escapes = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;',
    }
    return ''.join(html_escapes.get(c, c) for c in str(text))


SPECIFIC_ATTRS_MAP = {
    'className': 'class',
    'viewBox': 'viewBox',
    'preserveAspectRatio': 'preserveAspectRatio',
    'gradientUnits': 'gradientUnits',
    'gradientTransform': 'gradientTransform',
    'patternUnits': 'patternUnits',
    'patternContentUnits': 'patternContentUnits',
    'patternTransform': 'patternTransform',
    'maskUnits': 'maskUnits',
    'maskContentUnits': 'maskContentUnits',
    'clipPathUnits': 'clipPathUnits',
    'primitiveUnits': 'primitiveUnits',
    'filterUnits': 'filterUnits',
    'markerUnits': 'markerUnits',
    'markerWidth': 'markerWidth',
    'markerHeight': 'markerHeight',
    'refX': 'refX',
    'refY': 'refY',
    'xmlLang': 'xml:lang',
    'xmlSpace': 'xml:space',
    'xmlnsXlink': 'xmlns:xlink',
    'xlinkHref': 'href',
    'xlinkTitle': 'xlink:title',
    'xlinkShow': 'xlink:show',
    'xlinkActuate': 'xlink:actuate',
    'textLength': 'textLength',
    'lengthAdjust': 'lengthAdjust',
    'repeatCount': 'repeatCount',
    'repeatDur': 'repeatDur',
    'calcMode': 'calcMode',
    'keyTimes': 'keyTimes',
    'keySplines': 'keySplines',
    'keyPoints': 'keyPoints',
    'stdDeviation': 'stdDeviation',
    'baseFrequency': 'baseFrequency',
    'numOctaves': 'numOctaves',
    'pathLength': 'pathLength',
    'systemLanguage': 'systemLanguage',
    'requiredFeatures': 'requiredFeatures',
    'requiredExtensions': 'requiredExtensions',
}


def to_svg_attr(name: str) -> str:
    """Convert camelCase attribute name to kebab-case SVG attribute."""
    if name in SPECIFIC_ATTRS_MAP:
        return SPECIFIC_ATTRS_MAP[name]
    
    # Convert camelCase to kebab-case
    import re
    return re.sub(r'([a-z])([A-Z])', r'\1-\2', name).lower()


def render_attrs(props: Dict[str, Any]) -> str:
    """Render element attributes to string."""
    if not props:
        return ''
    
    # Exclude children from attributes
    attrs = {k: v for k, v in props.items() if k != 'children'}
    
    result = []
    for key, value in attrs.items():
        if value is None or value == '':
            continue
        
        attr_name = to_svg_attr(key)
        if isinstance(value, str):
            attr_value = escape_html(value)
        else:
            attr_value = str(value)
        
        result.append(f' {attr_name}="{attr_value}"')
    
    return ''.join(result)


def render_style(style: Optional[Dict[str, Any]]) -> str:
    """Render style object to string."""
    if not style or not style:
        return ''
    
    style_parts = []
    for key, value in style.items():
        # Convert camelCase to kebab-case
        import re
        css_key = re.sub(r'([A-Z])', r'-\1', key).lower()
        style_parts.append(f'{css_key}: {value};')
    
    style_str = ' '.join(style_parts)
    return f' style="{escape_html(style_str)}"'


def get_children(element: Dict[str, Any]) -> List[Any]:
    """Extract children from element."""
    props = element.get('props', {})
    children = props.get('children')
    
    if children is None:
        return []
    
    if isinstance(children, list):
        return children
    
    return [children]


def is_fragment(element: Dict[str, Any]) -> bool:
    """Check if element is a fragment."""
    return element.get('type') is Fragment


def render_element(element: Any, context: Optional[Dict[str, Any]] = None) -> str:
    """Render a single element to SVG string."""
    if context is None:
        context = {'defs': {}}
    
    if element is None:
        return ''
    
    if isinstance(element, (str, int, float)):
        return escape_html(str(element))
    
    if isinstance(element, bool):
        return ''
    
    if isinstance(element, list):
        return ''.join(render_element(child, context) for child in element)
    
    if not isinstance(element, dict):
        return ''
    
    element_type = element.get('type')
    props = element.get('props', {})
    
    # Handle Fragment
    if is_fragment(element):
        children = get_children(element)
        return ''.join(render_element(child, context) for child in children)
    
    # Handle function components (call them)
    if callable(element_type):
        rendered = element_type(props)
        return render_element(rendered, context)
    
    # Handle Defs (collect for later)
    if element_type == 'defs':
        children = get_children(element)
        for child in children:
            if isinstance(child, dict) and child.get('props', {}).get('id'):
                context['defs'][child['props']['id']] = child
        return ''
    
    # Get children
    children = get_children(element)
    children_content = ''.join(render_element(child, context) for child in children)
    
    # Render attributes
    attrs = render_attrs(props)
    tag_name = str(element_type)
    
    if not children_content:
        return f'<{tag_name}{attrs} />'
    
    return f'<{tag_name}{attrs}>{children_content}</{tag_name}>'


def get_element_bounds(element: Any) -> Optional[Dict[str, float]]:
    """Get bounding box of an element."""
    if not isinstance(element, dict):
        return None
    
    props = element.get('props', {})
    x = props.get('x', 0)
    y = props.get('y', 0)
    width = props.get('width')
    height = props.get('height')
    
    if width is not None and height is not None:
        return {
            'x': float(x),
            'y': float(y),
            'width': float(width),
            'height': float(height)
        }
    
    # Try to get bounds from children
    children = get_children(element)
    if children:
        bounds_list = [get_element_bounds(child) for child in children]
        bounds_list = [b for b in bounds_list if b is not None]
        
        if bounds_list:
            min_x = min(b['x'] for b in bounds_list)
            min_y = min(b['y'] for b in bounds_list)
            max_x = max(b['x'] + b['width'] for b in bounds_list)
            max_y = max(b['y'] + b['height'] for b in bounds_list)
            
            return {
                'x': min_x,
                'y': min_y,
                'width': max_x - min_x,
                'height': max_y - min_y
            }
    
    return {
        'x': float(x),
        'y': float(y),
        'width': float(width) if width is not None else 0,
        'height': float(height) if height is not None else 0
    }


def render_svg(
    element: Any,
    props: Optional[Dict[str, Any]] = None
) -> str:
    """Render element tree to SVG string."""
    props = props or {}
    context = {'defs': {}}
    
    # Process element (expand function components, etc.)
    processed = process_element(element, context)
    if not processed:
        return ''
    
    # Render content
    if isinstance(processed, list):
        content = ''.join(render_element(el, context) for el in processed)
    else:
        content = render_element(processed, context)
    
    # Build SVG attributes
    x = props.get('x', 0)
    y = props.get('y', 0)
    width = props.get('width')
    height = props.get('height')
    style = props.get('style')
    view_box = props.get('viewBox')
    
    svg_props = {
        'xmlns': 'http://www.w3.org/2000/svg',
        **{k: v for k, v in props.items() if k not in ['x', 'y', 'width', 'height', 'style', 'viewBox']}
    }
    
    # Calculate viewBox if not provided
    if not view_box:
        if width and height:
            view_box = f'{x} {y} {width} {height}'
        else:
            bounds = get_element_bounds(processed)
            if bounds:
                view_box = f'{bounds["x"]} {bounds["y"]} {bounds["width"]} {bounds["height"]}'
    
    if view_box:
        svg_props['viewBox'] = view_box
    
    attrs = render_attrs(svg_props)
    style_str = render_style(style)
    
    # Render defs
    defs_content = ''
    if context['defs']:
        defs_children = ''.join(render_element(def_el, context) for def_el in context['defs'].values())
        defs_content = f'<defs>{defs_children}</defs>'
    
    return f'<svg{attrs}{style_str}>{defs_content}{content}</svg>'


def process_element(element: Any, context: Dict[str, Any]) -> Any:
    """Process element tree (expand function components, handle fragments, etc.)."""
    if element is None or isinstance(element, bool):
        return None
    
    if isinstance(element, (str, int, float)):
        return element
    
    if isinstance(element, list):
        processed = [process_element(child, context) for child in element]
        return [p for p in processed if p is not None]
    
    if not isinstance(element, dict):
        return element
    
    element_type = element.get('type')
    props = element.get('props', {})
    
    # Handle Fragment
    if is_fragment(element):
        children = get_children(element)
        processed = [process_element(child, context) for child in children]
        return [p for p in processed if p is not None]
    
    # Handle function components
    if callable(element_type):
        rendered = element_type(props)
        return process_element(rendered, context)
    
    # Process children
    children = get_children(element)
    if children:
        processed_children = [process_element(child, context) for child in children]
        processed_children = [p for p in processed_children if p is not None]
        
        if processed_children:
            new_props = {**props, 'children': processed_children}
            return {**element, 'props': new_props}
    
    return element

