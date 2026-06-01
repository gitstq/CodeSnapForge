"""Core code image generator for CodeSnapForge."""

import io
import math
import re
from pathlib import Path
from typing import Optional, Tuple, Union

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from pygments import highlight
from pygments.lexers import get_lexer_by_name, guess_lexer, TextLexer
from pygments.formatters import get_formatter_by_name

from .config import Config, WindowStyle
from .themes import Theme, ThemeManager


class CodeImageGenerator:
    """Generate beautiful images from code snippets."""
    
    # Font fallbacks
    FONT_FALLBACKS = [
        "JetBrains Mono",
        "Fira Code",
        "Source Code Pro",
        "Consolas",
        "Monaco",
        "Courier New",
        "DejaVu Sans Mono",
        "Liberation Mono",
    ]
    
    def __init__(self, config: Optional[Config] = None) -> None:
        """Initialize the generator with configuration."""
        self.config = config or Config()
        self.theme_manager = ThemeManager()
        self._font: Optional[ImageFont.FreeTypeFont] = None
        self._line_number_font: Optional[ImageFont.FreeTypeFont] = None
    
    def _get_font(self, size: int) -> ImageFont.FreeTypeFont:
        """Get a font with fallback support."""
        if self._font is None or self._font.size != size:
            font_paths = []
            
            # Add custom font path if specified
            if self.config.font_path:
                font_paths.append(self.config.font_path)
            
            # Add system font paths
            fonts_to_try = [self.config.font_family] + self.FONT_FALLBACKS
            
            for font_name in fonts_to_try:
                try:
                    self._font = ImageFont.truetype(font_name, size)
                    return self._font
                except Exception:
                    continue
            
            # Fallback to default
            self._font = ImageFont.load_default()
        
        return self._font
    
    def _get_line_number_font(self, size: int) -> ImageFont.FreeTypeFont:
        """Get font for line numbers (slightly smaller)."""
        if self._line_number_font is None:
            try:
                self._line_number_font = ImageFont.truetype(
                    self._get_font(size).path, 
                    max(size - 2, 8)
                )
            except Exception:
                self._line_number_font = self._get_font(size)
        return self._line_number_font
    
    def _calculate_text_size(self, text: str, font: ImageFont.FreeTypeFont) -> Tuple[int, int]:
        """Calculate text size using PIL."""
        bbox = font.getbbox(text)
        return bbox[2] - bbox[0], bbox[3] - bbox[1]
    
    def _wrap_text(self, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
        """Wrap text to fit within max_width."""
        lines = []
        for line in text.split('\n'):
            if not line:
                lines.append('')
                continue
            
            current_line = ""
            for char in line:
                test_line = current_line + char
                width, _ = self._calculate_text_size(test_line, font)
                if width <= max_width:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = char
            
            if current_line:
                lines.append(current_line)
        
        return lines
    
    def _draw_window_controls(
        self, 
        draw: ImageDraw.ImageDraw, 
        x: int, 
        y: int, 
        theme: Theme,
        style: WindowStyle
    ) -> int:
        """Draw window control buttons. Returns the x position after controls."""
        if style == WindowStyle.NONE or not self.config.show_window_controls:
            return x
        
        colors = theme.window_controls
        button_size = 12
        button_spacing = 8
        
        # Draw close button (red)
        draw.ellipse(
            [x, y, x + button_size, y + button_size],
            fill=colors[0]
        )
        x += button_size + button_spacing
        
        # Draw minimize button (yellow)
        draw.ellipse(
            [x, y, x + button_size, y + button_size],
            fill=colors[1]
        )
        x += button_size + button_spacing
        
        # Draw maximize button (green)
        draw.ellipse(
            [x, y, x + button_size, y + button_size],
            fill=colors[2]
        )
        x += button_size + button_spacing
        
        return x + 10  # Extra padding after controls
    
    def _draw_title_bar(
        self,
        draw: ImageDraw.ImageDraw,
        width: int,
        height: int,
        theme: Theme,
        style: WindowStyle,
        title: str = ""
    ) -> None:
        """Draw the window title bar."""
        # Draw title bar background
        draw.rectangle([0, 0, width, height], fill=theme.title_bar)
        
        # Draw window controls
        if self.config.show_window_controls and style != WindowStyle.NONE:
            self._draw_window_controls(draw, 15, (height - 12) // 2, theme, style)
        
        # Draw title text
        if title:
            font = self._get_font(12)
            text_width, text_height = self._calculate_text_size(title, font)
            text_x = (width - text_width) // 2
            text_y = (height - text_height) // 2
            draw.text(
                (text_x, text_y),
                title,
                font=font,
                fill=theme.title_text
            )
    
    def _highlight_code(self, code: str, language: Optional[str] = None) -> list[Tuple[str, str]]:
        """
        Highlight code and return list of (text, token_type) tuples.
        """
        # Get lexer
        if language:
            try:
                lexer = get_lexer_by_name(language)
            except Exception:
                lexer = TextLexer()
        else:
            try:
                lexer = guess_lexer(code)
            except Exception:
                lexer = TextLexer()
        
        # Get tokens
        tokens = list(lexer.get_tokens(code))
        return tokens
    
    def generate(
        self,
        code: str,
        language: Optional[str] = None,
        filename: Optional[str] = None,
        output_path: Optional[Union[str, Path]] = None
    ) -> Image.Image:
        """
        Generate an image from code.
        
        Args:
            code: The source code to render
            language: Programming language for syntax highlighting
            filename: Optional filename to display in title bar
            output_path: Optional path to save the image
            
        Returns:
            PIL Image object
        """
        # Get theme
        theme = self.theme_manager.get_theme(self.config.theme_name)
        
        # Get font
        font = self._get_font(self.config.font_size)
        line_number_font = self._get_line_number_font(self.config.font_size)
        
        # Calculate line number width
        lines = code.split('\n')
        max_line_number = len(lines)
        line_number_width = 0
        if self.config.show_line_numbers:
            line_num_text = str(max_line_number)
            line_number_width, _ = self._calculate_text_size(line_num_text, line_number_font)
            line_number_width += 20  # Padding
        
        # Calculate content dimensions
        content_width = self.config.width - (2 * self.config.padding) - line_number_width
        
        # Wrap lines if needed
        wrapped_lines: list[tuple[Optional[int], str]] = []
        for i, line in enumerate(lines, 1):
            wrapped = self._wrap_text(line, font, content_width)
            for j, wrapped_line in enumerate(wrapped):
                if j == 0:
                    wrapped_lines.append((i, wrapped_line))
                else:
                    wrapped_lines.append((None, wrapped_line))
        
        # Calculate image dimensions
        char_width, char_height = self._calculate_text_size("M", font)
        
        # Title bar height
        title_bar_height = 40 if self.config.window_style != WindowStyle.NONE else 0
        
        # Content area
        code_height = len(wrapped_lines) * self.config.line_height
        content_height = code_height + (2 * self.config.padding)
        
        # Total image size
        img_width = self.config.width + (2 * self.config.background_padding)
        img_height = content_height + title_bar_height + (2 * self.config.background_padding)
        
        # Create image
        img = Image.new('RGBA', (img_width, img_height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        
        # Draw shadow
        shadow_offset = self.config.shadow_offset
        shadow_blur = self.config.shadow_blur
        shadow_rect = [
            self.config.background_padding + shadow_offset[0],
            self.config.background_padding + shadow_offset[1],
            self.config.background_padding + self.config.width + shadow_offset[0],
            self.config.background_padding + content_height + title_bar_height + shadow_offset[1]
        ]
        
        # Draw blurred shadow
        shadow_img = Image.new('RGBA', (img_width, img_height), (0, 0, 0, 0))
        shadow_draw = ImageDraw.Draw(shadow_img)
        shadow_draw.rounded_rectangle(
            shadow_rect,
            radius=self.config.corner_radius,
            fill=(0, 0, 0, 80)
        )
        shadow_img = shadow_img.filter(ImageFilter.GaussianBlur(shadow_blur // 2))
        img = Image.alpha_composite(img, shadow_img)
        draw = ImageDraw.Draw(img)
        
        # Draw main window background
        window_rect = [
            self.config.background_padding,
            self.config.background_padding,
            self.config.background_padding + self.config.width,
            self.config.background_padding + content_height + title_bar_height
        ]
        draw.rounded_rectangle(
            window_rect,
            radius=self.config.corner_radius,
            fill=theme.background
        )
        
        # Draw title bar
        if title_bar_height > 0:
            title = filename or ""
            # Clip title bar to rounded corners
            title_bar_img = Image.new('RGBA', (img_width, img_height), (0, 0, 0, 0))
            title_bar_draw = ImageDraw.Draw(title_bar_img)
            self._draw_title_bar(
                title_bar_draw,
                self.config.width,
                title_bar_height,
                theme,
                self.config.window_style,
                title
            )
            
            # Mask to rounded rectangle
            mask = Image.new('L', (img_width, img_height), 0)
            mask_draw = ImageDraw.Draw(mask)
            mask_draw.rounded_rectangle(
                window_rect,
                radius=self.config.corner_radius,
                fill=255
            )
            
            # Composite title bar
            img = Image.alpha_composite(img, title_bar_img)
            draw = ImageDraw.Draw(img)
        
        # Draw code content
        content_y = self.config.background_padding + title_bar_height + self.config.padding
        content_x = self.config.background_padding + self.config.padding + line_number_width
        
        # Get highlighted tokens
        tokens = self._highlight_code(code, language)
        
        # Draw line by line
        current_line = 0
        current_x = content_x
        
        for token_type, value in tokens:
            if value == '\n':
                current_line += 1
                current_x = content_x
                continue
            
            if '\n' in value:
                parts = value.split('\n')
                for i, part in enumerate(parts):
                    if part:
                        color = self._get_token_color(token_type, theme)
                        draw.text(
                            (current_x, content_y + current_line * self.config.line_height),
                            part,
                            font=font,
                            fill=color
                        )
                        part_width, _ = self._calculate_text_size(part, font)
                        current_x += part_width
                    
                    if i < len(parts) - 1:
                        current_line += 1
                        current_x = content_x
            else:
                color = self._get_token_color(token_type, theme)
                draw.text(
                    (current_x, content_y + current_line * self.config.line_height),
                    value,
                    font=font,
                    fill=color
                )
                value_width, _ = self._calculate_text_size(value, font)
                current_x += value_width
        
        # Draw line numbers
        if self.config.show_line_numbers:
            line_num_x = self.config.background_padding + self.config.padding + 10
            for i, (line_num, _) in enumerate(wrapped_lines):
                if line_num is not None:
                    y = content_y + i * self.config.line_height
                    draw.text(
                        (line_num_x, y),
                        str(line_num),
                        font=line_number_font,
                        fill=theme.line_number
                    )
        
        # Save if path provided
        if output_path:
            output_path = Path(output_path)
            if self.config.output_format.lower() == 'png':
                # Convert to RGB for PNG
                rgb_img = Image.new('RGB', img.size, theme.background)
                rgb_img.paste(img, mask=img.split()[3])
                rgb_img.save(output_path, 'PNG')
            elif self.config.output_format.lower() in ['jpg', 'jpeg']:
                rgb_img = Image.new('RGB', img.size, theme.background)
                rgb_img.paste(img, mask=img.split()[3])
                rgb_img.save(output_path, 'JPEG', quality=self.config.quality)
        
        return img
    
    def _get_token_color(self, token_type, theme: Theme) -> str:
        """Get color for a token type."""
        from pygments.token import (
            Token, Comment, Keyword, Name, String, Number, Operator, Punctuation
        )
        
        token_str = str(token_type)
        
        if 'Comment' in token_str:
            return theme.comment
        elif 'Keyword' in token_str:
            return theme.keyword
        elif 'String' in token_str:
            return theme.string
        elif 'Number' in token_str:
            return theme.number
        elif 'Name.Function' in token_str or 'Name.Builtin' in token_str:
            return theme.function
        elif 'Name.Class' in token_str:
            return theme.class_name
        elif 'Operator' in token_str:
            return theme.operator
        elif 'Punctuation' in token_str:
            return theme.punctuation
        else:
            return theme.foreground
