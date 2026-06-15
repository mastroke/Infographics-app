"""AI playground type definitions."""
from typing import Dict, Optional, TypedDict


class AIConfig(TypedDict, total=False):
    """AI configuration."""
    api_key: Optional[str]
    model: Optional[str]
    vertex_ai: bool


class AIModelConfig(TypedDict, total=False):
    """AI model configuration for requests."""
    api_key: str
    model: str
    vertex_ai: bool

