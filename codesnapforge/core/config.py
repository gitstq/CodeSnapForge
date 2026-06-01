"""Configuration classes for CodeSnapForge."""

from dataclasses import dataclass, field
from enum import Enum
from typing import Optional, Tuple
from pathlib import Path


class WindowStyle(Enum):
    """Window style options for code screenshots."""
    
    MACOS = "macos"
    WINDOWS = "windows"
    LINUX = "linux"
    MINIMAL = "minimal"
    NONE = "none"


@dataclass
class Config:
    """Configuration for code image generation."""
    
    # Image dimensions
    width: int = 800
    padding: int = 40
    line_height: int = 24
    font_size: int = 14
    
    # Window style
    window_style: WindowStyle = WindowStyle.MACOS
    show_line_numbers: bool = True
    show_window_controls: bool = True
    
    # Font settings
    font_family: str = "JetBrains Mono"
    font_path: Optional[str] = None
    
    # Theme
    theme_name: str = "dracula"
    
    # Output
    output_format: str = "png"
    quality: int = 95
    
    # Advanced
    shadow_blur: int = 20
    shadow_offset: Tuple[int, int] = field(default_factory=lambda: (0, 10))
    corner_radius: int = 12
    background_padding: int = 20
    
    def __post_init__(self) -> None:
        """Validate configuration."""
        if self.width < 200:
            raise ValueError("Width must be at least 200 pixels")
        if self.font_size < 8:
            raise ValueError("Font size must be at least 8")
        if self.padding < 0:
            raise ValueError("Padding cannot be negative")
