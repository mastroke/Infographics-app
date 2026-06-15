"""Main Infographic class."""
from typing import Any, Dict, Optional
from ..options import parse_options, ParsedInfographicOptions, InfographicOptions
from ..svg import render_svg
from ..utils.svg import parse_svg


class Infographic:
    """Main infographic class for generating infographics."""
    
    def __init__(self, options: InfographicOptions):
        """Initialize infographic with options."""
        self.options = options
        self.parsed_options: Optional[ParsedInfographicOptions] = None
        self.svg_string: Optional[str] = None
        self.svg_element = None
    
    def _parse_options(self):
        """Parse options if not already parsed."""
        if self.parsed_options is None:
            self.parsed_options = parse_options(self.options)
    
    def compose(self) -> str:
        """Compose the SVG template and return SVG string."""
        self._parse_options()
        
        if not self.parsed_options:
            raise ValueError("Failed to parse options")
        
        design = self.parsed_options.get('design', {})
        data = self.parsed_options.get('data', {})
        
        structure = design.get('structure', {})
        title = design.get('title', {})
        item = design.get('item', {})
        items = design.get('items', [])
        
        structure_component = structure.get('component')
        title_component = title.get('component')
        item_component = item.get('component')
        items_components = [it.get('component') for it in items]
        
        if not structure_component:
            raise ValueError("Structure component not found")
        
        # Call structure component with data and sub-components
        structure_props = structure.get('props', {})
        svg_element = structure_component({
            'data': data,
            'Title': title_component,
            'Item': item_component,
            'Items': items_components,
            'options': self.parsed_options,
            **structure_props,
        })
        
        # Render to SVG string
        svg_string = render_svg(svg_element)
        self.svg_string = svg_string
        
        return svg_string
    
    def render(self) -> str:
        """Render the infographic and return SVG string."""
        if self.svg_string is None:
            self.compose()
        
        # Parse SVG to element tree
        if self.svg_string:
            try:
                self.svg_element = parse_svg(self.svg_string)
            except Exception:
                pass  # Keep as string if parsing fails
        
        return self.svg_string or ''
    
    def to_data_url(self, format: str = 'svg') -> str:
        """Export infographic to data URL."""
        svg_str = self.render()
        
        if format == 'svg':
            import base64
            svg_data = base64.b64encode(svg_str.encode('utf-8')).decode('utf-8')
            return f'data:image/svg+xml;base64,{svg_data}'
        elif format == 'png':
            # Would need cairosvg or similar for PNG export
            raise NotImplementedError("PNG export requires additional dependencies")
        else:
            raise ValueError(f"Unsupported format: {format}")
    
    def get_svg_string(self) -> Optional[str]:
        """Get the SVG string."""
        return self.svg_string

