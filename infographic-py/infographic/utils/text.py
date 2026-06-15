"""Text utility functions."""
from ..renderer.types import TextAlignment


def get_text_alignment(alignment: Optional[str]) -> TextAlignment:
    """Parse text alignment string to tuple."""
    if not alignment:
        return ('LEFT', 'TOP')
    
    parts = alignment.split()
    horizontal = parts[0] if len(parts) > 0 else 'CENTER'
    vertical = parts[1] if len(parts) > 1 else 'MIDDLE'
    
    return (horizontal, vertical)

