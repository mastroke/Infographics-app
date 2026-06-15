"""SVG component builders - replacement for JSX components."""
from typing import Any, Dict, List, Optional, Union
from xml.etree.ElementTree import Element


# Fragment symbol
Fragment = object()


def create_element(
    tag: str,
    props: Optional[Dict[str, Any]] = None,
    children: Optional[Union[str, List[Any], Any]] = None
) -> Dict[str, Any]:
    """Create an SVG element representation."""
    element = {
        'type': tag,
        'props': props or {}
    }
    if children is not None:
        element['props']['children'] = children
    return element


def create_fragment(children: Optional[Union[List[Any], Any]] = None) -> Dict[str, Any]:
    """Create a fragment (group of elements without a container)."""
    return {
        'type': Fragment,
        'props': {'children': children or []}
    }


def Group(props: Optional[Dict[str, Any]] = None, children: Optional[Any] = None) -> Dict[str, Any]:
    """Create a group element."""
    props = props or {}
    x = props.get('x', 0)
    y = props.get('y', 0)
    
    if x or y:
        transform = props.get('transform', '')
        if transform:
            transform = f"{transform} translate({x}, {y})"
        else:
            transform = f"translate({x}, {y})"
        props['transform'] = transform
    
    return create_element('g', props, children)


def Rect(props: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Create a rectangle element."""
    return create_element('rect', props)


def Text(props: Optional[Dict[str, Any]] = None, children: Optional[Any] = None) -> Dict[str, Any]:
    """Create a text element with alignment support."""
    props = props or {}
    
    # Extract text-specific props
    x = props.get('x', 0)
    y = props.get('y', 0)
    width = props.get('width', 0)
    height = props.get('height', 0)
    align_horizontal = props.pop('alignHorizontal', 'left')
    align_vertical = props.pop('alignVertical', 'top')
    font_size = props.get('fontSize', 14)
    font_family = props.get('fontFamily')
    font_style = props.get('fontStyle')
    font_weight = props.get('fontWeight')
    text_decoration = props.get('textDecoration')
    letter_spacing = props.get('letterSpacing')
    word_spacing = props.get('wordSpacing')
    opacity = props.get('opacity')
    fill = props.get('fill', 'black')
    line_height = props.get('lineHeight')
    word_wrap = props.get('wordWrap')
    background_color = props.get('backgroundColor', 'none')
    background_opacity = props.get('backgroundOpacity', 1)
    background_radius = props.get('backgroundRadius', 0)
    element_id = props.get('id')
    
    # Calculate text position
    text_anchor_map = {
        'center': 'middle',
        'right': 'end',
        'left': 'start'
    }
    
    text_x = (
        x + width / 2 if align_horizontal == 'center'
        else x + width if align_horizontal == 'right'
        else x
    )
    
    # Calculate text Y
    if align_vertical == 'middle':
        text_y = y + height / 2
    elif align_vertical == 'bottom':
        text_y = y + height
    else:
        fz = float(font_size)
        ratio = 0.88
        if line_height and line_height > 1:
            line_height_px = fz * line_height
            extra_space = line_height_px - fz
            text_y = y + extra_space / 2 + fz * ratio
        else:
            text_y = y + fz * ratio
    
    # Dominant baseline
    if align_vertical == 'middle':
        dominant_baseline = 'central'
    elif align_vertical == 'bottom':
        dominant_baseline = 'baseline'
    else:
        dominant_baseline = 'baseline'
    
    # Build text props
    text_props = {
        'data-element-type': 'text',
        'x': text_x,
        'y': text_y,
        'fill': fill,
        'fontSize': font_size,
        'textAnchor': text_anchor_map.get(align_horizontal, 'start'),
        'dominantBaseline': dominant_baseline,
        'data-text-alignment': f'{align_horizontal.upper()} {align_vertical.upper()}',
    }
    
    if width:
        text_props['width'] = width
    if height:
        text_props['height'] = height
    if x:
        text_props['data-x'] = x
    if y:
        text_props['data-y'] = y
    if line_height is not None:
        text_props['line-height'] = line_height
    if word_wrap is not None:
        text_props['data-word-wrap'] = word_wrap
    if font_family:
        text_props['fontFamily'] = font_family
    if font_style:
        text_props['fontStyle'] = font_style
    if font_weight:
        text_props['fontWeight'] = font_weight
    if text_decoration and text_decoration != 'none':
        text_props['textDecoration'] = text_decoration
    if letter_spacing:
        text_props['letterSpacing'] = letter_spacing
    if word_spacing:
        text_props['wordSpacing'] = word_spacing
    if opacity is not None and opacity != 1:
        text_props['opacity'] = opacity
    
    # Add remaining props
    text_props.update({k: v for k, v in props.items() if k not in [
        'x', 'y', 'width', 'height', 'alignHorizontal', 'alignVertical',
        'fontSize', 'fontFamily', 'fontStyle', 'fontWeight', 'textDecoration',
        'letterSpacing', 'wordSpacing', 'opacity', 'fill', 'lineHeight',
        'wordWrap', 'backgroundColor', 'backgroundOpacity', 'backgroundRadius', 'id'
    ]})
    
    if children is not None:
        text_props['children'] = children
    
    # Container props
    container_props = {}
    if x:
        container_props['x'] = x
    if y:
        container_props['y'] = y
    if width:
        container_props['width'] = width
    if height:
        container_props['height'] = height
    if element_id:
        container_props['id'] = element_id
    
    has_background = background_color and background_color != 'none'
    
    if not has_background:
        return create_element('text', {**container_props, **text_props})
    
    # With background
    rect_props = {
        'data-element-type': 'shape',
        'x': x,
        'y': y,
        'width': width,
        'height': height,
        'fill': background_color,
        'fillOpacity': background_opacity,
        'rx': background_radius,
        'ry': background_radius,
    }
    
    return Group({
        **container_props,
        'children': [
            create_element('rect', rect_props),
            create_element('text', text_props, children)
        ]
    })


def Path(props: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Create a path element."""
    return create_element('path', props)


def Polygon(props: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Create a polygon element."""
    return create_element('polygon', props)


def Ellipse(props: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Create an ellipse element."""
    return create_element('ellipse', props)


def Defs(props: Optional[Dict[str, Any]] = None, children: Optional[Any] = None) -> Dict[str, Any]:
    """Create a defs element."""
    return create_element('defs', props, children)

