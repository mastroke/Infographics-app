"""Palette utility functions."""
from typing import Any, Callable, Dict, List, Optional, Union
from ..types import Palette


def get_palette_color(
    palette: Optional[Palette],
    indexes: List[int],
    count: int
) -> Optional[str]:
    """Get color from palette based on index."""
    if not palette:
        return None
    
    if isinstance(palette, str):
        return palette
    
    if isinstance(palette, list):
        if not palette:
            return None
        index = indexes[0] if indexes else 0
        return palette[index % len(palette)]
    
    if callable(palette):
        index = indexes[0] if indexes else 0
        ratio = index / max(count, 1)
        return palette(ratio, index, count)
    
    return None

