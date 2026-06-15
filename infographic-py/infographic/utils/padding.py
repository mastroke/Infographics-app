"""Padding utility functions."""
from typing import List, Union
from ..types import Padding, ParsedPadding


def parse_padding(padding: Union[Padding, None]) -> ParsedPadding:
    """Parse padding value to [top, right, bottom, left] tuple."""
    if padding is None:
        return (0, 0, 0, 0)
    
    if isinstance(padding, (int, float)):
        p = float(padding)
        return (p, p, p, p)
    
    if isinstance(padding, (list, tuple)):
        length = len(padding)
        if length == 1:
            p = float(padding[0])
            return (p, p, p, p)
        elif length == 2:
            return (float(padding[0]), float(padding[1]), float(padding[0]), float(padding[1]))
        elif length == 3:
            return (float(padding[0]), float(padding[1]), float(padding[2]), float(padding[1]))
        elif length >= 4:
            return (float(padding[0]), float(padding[1]), float(padding[2]), float(padding[3]))
    
    return (0, 0, 0, 0)

