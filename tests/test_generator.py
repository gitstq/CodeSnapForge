"""Tests for the code image generator."""

import pytest
from pathlib import Path
import tempfile

from codesnapforge.core.generator import CodeImageGenerator
from codesnapforge.core.config import Config, WindowStyle
from codesnapforge.core.themes import ThemeManager


class TestCodeImageGenerator:
    """Test cases for CodeImageGenerator."""
    
    def test_basic_generation(self):
        """Test basic image generation."""
        code = "print('Hello, World!')"
        generator = CodeImageGenerator()
        img = generator.generate(code)
        
        assert img is not None
        assert img.size[0] > 0
        assert img.size[1] > 0
    
    def test_generation_with_language(self):
        """Test generation with specified language."""
        code = "def hello(): pass"
        generator = CodeImageGenerator()
        img = generator.generate(code, language="python")
        
        assert img is not None
    
    def test_generation_with_theme(self):
        """Test generation with different themes."""
        code = "console.log('test');"
        
        themes = ["dracula", "monokai", "github-dark"]
        
        for theme_name in themes:
            config = Config(theme_name=theme_name)
            generator = CodeImageGenerator(config)
            img = generator.generate(code)
            
            assert img is not None, f"Failed to generate with theme {theme_name}"
    
    def test_generation_with_window_styles(self):
        """Test generation with different window styles."""
        code = "// Test code"
        
        styles = [WindowStyle.MACOS, WindowStyle.WINDOWS, WindowStyle.MINIMAL, WindowStyle.NONE]
        
        for style in styles:
            config = Config(window_style=style)
            generator = CodeImageGenerator(config)
            img = generator.generate(code)
            
            assert img is not None, f"Failed to generate with style {style}"
    
    def test_save_to_file(self):
        """Test saving generated image to file."""
        code = "# Test code"
        
        with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
            generator = CodeImageGenerator()
            img = generator.generate(code, output_path=tmp.name)
            
            assert Path(tmp.name).exists()
            
            # Cleanup
            Path(tmp.name).unlink()
    
    def test_multiline_code(self):
        """Test generation with multiline code."""
        code = """def fibonacci(n):
    if n <= 0:
        return []
    sequence = [0, 1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence
"""
        generator = CodeImageGenerator()
        img = generator.generate(code)
        
        assert img is not None
        # Multiline code should produce taller image
        assert img.size[1] > 200
    
    def test_config_validation(self):
        """Test configuration validation."""
        with pytest.raises(ValueError):
            Config(width=100)  # Too small
        
        with pytest.raises(ValueError):
            Config(font_size=5)  # Too small
        
        with pytest.raises(ValueError):
            Config(padding=-10)  # Negative padding


class TestThemeManager:
    """Test cases for ThemeManager."""
    
    def test_get_builtin_theme(self):
        """Test getting a built-in theme."""
        manager = ThemeManager()
        theme = manager.get_theme("dracula")
        
        assert theme is not None
        assert theme.name == "dracula"
        assert theme.background is not None
    
    def test_list_themes(self):
        """Test listing available themes."""
        manager = ThemeManager()
        themes = manager.list_themes()
        
        assert len(themes) > 0
        assert "dracula" in themes
    
    def test_invalid_theme(self):
        """Test getting an invalid theme."""
        manager = ThemeManager()
        
        with pytest.raises(ValueError):
            manager.get_theme("nonexistent_theme_12345")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
