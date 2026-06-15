"""Options parser."""
from typing import Any, Dict, Optional
from .types import InfographicOptions, ParsedInfographicOptions
from ..templates import get_template
from ..themes import get_theme, generate_theme_colors
from ..utils.padding import parse_padding
from ..utils.color import is_dark_color
from ..designs.structures.registry import get_structure
from ..designs.items.registry import get_item
from ..designs.title import Title
from ..renderer.palettes.utils import get_palette_color


def merge_dicts(*dicts: Dict[str, Any]) -> Dict[str, Any]:
    """Merge multiple dictionaries."""
    result = {}
    for d in dicts:
        if d:
            result.update(d)
    return result


def parse_options(options: InfographicOptions) -> ParsedInfographicOptions:
    """Parse infographic options."""
    container = options.get('container', '#container')
    padding = options.get('padding', 0)
    template = options.get('template')
    design = options.get('design')
    theme = options.get('theme')
    theme_config = options.get('theme_config')
    
    # Extract rest options
    rest_options = {k: v for k, v in options.items() if k not in [
        'container', 'padding', 'template', 'design', 'theme', 'theme_config'
    ]}
    
    # Parse container (in browser this would be DOM element, here we keep as string/object)
    parsed_container = container
    if isinstance(container, str):
        # In browser: document.querySelector(container) || document.createElement('div')
        # In Python: keep as string for now, or use a container object
        parsed_container = container
    
    # Get template options
    template_options = {}
    if template:
        template_config = get_template(template)
        if template_config:
            template_options = template_config
    
    template_design = template_options.get('design')
    rest_template_options = {k: v for k, v in template_options.items() if k != 'design'}
    
    # Merge design
    merged_design = merge_dicts(template_design or {}, design or {})
    
    return {
        **rest_template_options,
        **rest_options,
        'container': parsed_container,
        'padding': parse_padding(padding),
        'template': template,
        'design': parse_design(merged_design, options),
        'theme': theme,
        'theme_config': parse_theme(
            theme,
            merge_dicts(rest_template_options.get('theme_config', {}), theme_config or {})
        ),
    }


def normalize_with_type(obj: Any) -> Dict[str, Any]:
    """Normalize string or dict to dict with type."""
    if isinstance(obj, str):
        return {'type': obj}
    if isinstance(obj, dict):
        if 'type' not in obj:
            raise ValueError('Type is required')
        return obj
    raise ValueError(f'Invalid type: {type(obj)}')


def parse_design(
    config: Optional[Dict[str, Any]],
    options: InfographicOptions
) -> Dict[str, Any]:
    """Parse design configuration."""
    if not config:
        raise ValueError('Design is required')
    
    structure = config.get('structure')
    title = config.get('title')
    item = config.get('item')
    items = config.get('items')
    
    default_item = parse_design_item(item or (items[0] if items else None), options)
    
    return {
        'structure': parse_design_structure(structure),
        'title': parse_design_title(title, options),
        'item': default_item,
        'items': [default_item] if not items else [
            parse_design_item(item_config, options) for item_config in items
        ],
    }


def parse_design_structure(config: Optional[Any]) -> Dict[str, Any]:
    """Parse structure configuration."""
    if not config:
        raise ValueError('Structure is required in design or template')
    
    normalized = normalize_with_type(config)
    structure_type = normalized['type']
    user_props = {k: v for k, v in normalized.items() if k != 'type'}
    
    structure = get_structure(structure_type)
    if not structure:
        raise ValueError(f'Structure {structure_type} not found')
    
    component = structure.get('component')
    if not component:
        raise ValueError(f'Structure {structure_type} has no component')
    
    return {
        **structure,
        'component': lambda props: component({**props, **user_props}),
    }


def parse_design_title(
    config: Optional[Any],
    options: InfographicOptions
) -> Dict[str, Any]:
    """Parse title configuration."""
    if not config:
        return {'component': None}
    
    normalized = normalize_with_type(config)
    title_type = normalized.get('type', 'default')
    user_props = {k: v for k, v in normalized.items() if k != 'type'}
    
    theme_config = options.get('theme_config', {})
    background = theme_config.get('color_bg', '#fff')
    theme_colors = generate_colors(background, background)
    
    # Use default title component
    return {
        'component': lambda props: Title({**props, 'themeColors': theme_colors, **user_props})
    }


def parse_design_item(
    config: Optional[Any],
    options: InfographicOptions
) -> Dict[str, Any]:
    """Parse item configuration."""
    if not config:
        raise ValueError('Item is required in design or template')
    
    normalized = normalize_with_type(config)
    item_type = normalized['type']
    user_props = {k: v for k, v in normalized.items() if k != 'type'}
    
    item = get_item(item_type)
    if not item:
        raise ValueError(f'Item {item_type} not found')
    
    component = item.get('component')
    if not component:
        raise ValueError(f'Item {item_type} has no component')
    
    item_options = item.get('options', {})
    
    def item_component(props: Dict[str, Any]) -> Any:
        indexes = props.get('indexes', [])
        data = options.get('data', {})
        theme_config = options.get('theme_config', {})
        background = theme_config.get('color_bg', '#fff')
        
        palette_color = get_palette_color(
            theme_config.get('palette'),
            indexes,
            len(data.get('items', []))
        )
        
        primary_color = palette_color or theme_config.get('color_primary') or '#FF356A'
        theme_colors = props.get('themeColors') or generate_colors(primary_color, background)
        
        rest_props = {k: v for k, v in props.items() if k != 'themeColors'}
        
        return component({
            'themeColors': theme_colors,
            **rest_props,
            **user_props,
        })
    
    return {
        **item,
        'component': item_component,
        'options': item_options,
    }


def parse_theme(
    theme: Optional[str],
    theme_config: Optional[Dict[str, Any]] = None
) -> Dict[str, Any]:
    """Parse theme configuration."""
    theme_config = theme_config or {}
    
    base = {}
    if theme:
        base_theme = get_theme(theme)
        if base_theme:
            base = base_theme
    
    parsed_theme_config = merge_dicts(base, theme_config)
    
    # Preserve palette and stylize from user config if provided
    if 'palette' in theme_config:
        parsed_theme_config['palette'] = theme_config['palette']
    elif 'palette' in base:
        parsed_theme_config['palette'] = base['palette']
    
    if 'stylize' in theme_config:
        parsed_theme_config['stylize'] = theme_config['stylize']
    elif 'stylize' in base:
        parsed_theme_config['stylize'] = base['stylize']
    
    if not parsed_theme_config.get('color_primary'):
        parsed_theme_config['color_primary'] = '#FF356A'
    
    if not parsed_theme_config.get('palette'):
        parsed_theme_config['palette'] = [parsed_theme_config['color_primary']]
    
    return parsed_theme_config


def generate_colors(color_primary: str, background: str = '#fff') -> Dict[str, Any]:
    """Generate theme colors."""
    return generate_theme_colors({
        'color_primary': color_primary,
        'is_dark_mode': is_dark_color(background),
        'color_bg': background,
    })

