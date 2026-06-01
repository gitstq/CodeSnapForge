"""
CodeSnapForge - A powerful and elegant code-to-image converter for developers.

🎨 Turn your code into beautiful, shareable images with customizable themes,
   fonts, and styling options.
"""

__version__ = "1.0.0"
__author__ = "CodeSnapForge Team"
__license__ = "MIT"

from .core.generator import CodeImageGenerator
from .core.themes import Theme, ThemeManager
from .core.config import Config, WindowStyle

__all__ = [
    "CodeImageGenerator",
    "Theme",
    "ThemeManager",
    "Config",
    "WindowStyle",
]
