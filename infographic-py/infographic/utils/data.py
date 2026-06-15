"""Data utility functions."""
from typing import Any, Dict, List, Optional
from ..types import Data, ItemDatum


def get_item_indexes(data: Data, indexes: List[int]) -> Optional[ItemDatum]:
    """Get item datum by indexes (for nested items)."""
    if not data or not data.get('items'):
        return None
    
    items = data['items']
    current = None
    
    for idx in indexes:
        if current is None:
            if idx < len(items):
                current = items[idx]
            else:
                return None
        else:
            children = current.get('children')
            if children and idx < len(children):
                current = children[idx]
            else:
                return None
    
    return current


def get_datum_by_indexes(data: Data, indexes: List[int]) -> Optional[ItemDatum]:
    """Alias for get_item_indexes."""
    return get_item_indexes(data, indexes)

