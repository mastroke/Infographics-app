"""Theme registry."""
from typing import Dict, List, Optional
from .types import ThemeConfig

THEME_REGISTRY: Dict[str, ThemeConfig] = {}


def register_theme(name: str, theme: ThemeConfig):
    """Register a theme configuration."""
    THEME_REGISTRY[name] = theme


def get_theme(name: str) -> Optional[ThemeConfig]:
    """Get a theme configuration by name."""
    return THEME_REGISTRY.get(name)


def get_themes() -> List[str]:
    """Get list of all registered theme names."""
    return list(THEME_REGISTRY.keys())

