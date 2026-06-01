"""Theme management for CodeSnapForge."""

from dataclasses import dataclass
from typing import Dict, Optional, Tuple
from pygments.style import Style
from pygments.token import (
    Token, Comment, Keyword, Name, String, Number, Operator, Punctuation,
    Generic, Literal, Text
)
from pygments.styles import get_style_by_name, get_all_styles


@dataclass
class Theme:
    """Theme configuration for code highlighting."""
    
    name: str
    background: str
    foreground: str
    
    # Syntax colors
    comment: str
    keyword: str
    string: str
    number: str
    function: str
    class_name: str
    operator: str
    punctuation: str
    
    # UI colors
    line_number: str
    line_number_background: str
    window_controls: Tuple[str, str, str]  # close, minimize, maximize
    selection: str
    cursor: str
    
    # Window styling
    title_bar: str
    title_text: str
    border: Optional[str] = None
    
    def to_pygments_style(self) -> type[Style]:
        """Convert to Pygments style class."""
        
        class CustomStyle(Style):
            default_style = ""
            styles = {
                Token: self.foreground,
                Comment: self.comment,
                Comment.Single: self.comment,
                Comment.Multiline: self.comment,
                Keyword: self.keyword,
                Keyword.Constant: self.keyword,
                Keyword.Declaration: self.keyword,
                Keyword.Namespace: self.keyword,
                Keyword.Reserved: self.keyword,
                Name: self.foreground,
                Name.Function: self.function,
                Name.Class: self.class_name,
                Name.Builtin: self.function,
                String: self.string,
                String.Doc: self.comment,
                Number: self.number,
                Operator: self.operator,
                Operator.Word: self.keyword,
                Punctuation: self.punctuation,
                Generic.Heading: f"bold {self.foreground}",
                Generic.Subheading: f"bold {self.foreground}",
                Generic.Deleted: f"{self.keyword}",
                Generic.Inserted: f"{self.string}",
                Generic.Error: f"bold {self.keyword}",
                Generic.Emph: "italic",
                Generic.Strong: "bold",
                Generic.Prompt: self.comment,
                Generic.Output: self.foreground,
                Generic.Traceback: self.keyword,
            }
        
        return CustomStyle


class ThemeManager:
    """Manager for code highlighting themes."""
    
    # Built-in themes
    BUILTIN_THEMES: Dict[str, Theme] = {
        "dracula": Theme(
            name="dracula",
            background="#282a36",
            foreground="#f8f8f2",
            comment="#6272a4",
            keyword="#ff79c6",
            string="#f1fa8c",
            number="#bd93f9",
            function="#50fa7b",
            class_name="#8be9fd",
            operator="#ff79c6",
            punctuation="#f8f8f2",
            line_number="#6272a4",
            line_number_background="#282a36",
            window_controls=("#ff5f56", "#ffbd2e", "#27c93f"),
            selection="#44475a",
            cursor="#f8f8f2",
            title_bar="#1e1f29",
            title_text="#f8f8f2",
        ),
        "monokai": Theme(
            name="monokai",
            background="#272822",
            foreground="#f8f8f2",
            comment="#75715e",
            keyword="#f92672",
            string="#e6db74",
            number="#ae81ff",
            function="#a6e22e",
            class_name="#66d9ef",
            operator="#f92672",
            punctuation="#f8f8f2",
            line_number="#75715e",
            line_number_background="#272822",
            window_controls=("#ff5f56", "#ffbd2e", "#27c93f"),
            selection="#49483e",
            cursor="#f8f8f2",
            title_bar="#1e1f1a",
            title_text="#f8f8f2",
        ),
        "github-dark": Theme(
            name="github-dark",
            background="#0d1117",
            foreground="#c9d1d9",
            comment="#8b949e",
            keyword="#ff7b72",
            string="#a5d6ff",
            number="#79c0ff",
            function="#d2a8ff",
            class_name="#ffa657",
            operator="#ff7b72",
            punctuation="#c9d1d9",
            line_number="#6e7681",
            line_number_background="#0d1117",
            window_controls=("#ff5f56", "#ffbd2e", "#27c93f"),
            selection="#264f78",
            cursor="#c9d1d9",
            title_bar="#010409",
            title_text="#c9d1d9",
        ),
        "github-light": Theme(
            name="github-light",
            background="#ffffff",
            foreground="#24292f",
            comment="#6e7781",
            keyword="#cf222e",
            string="#0a3069",
            number="#0550ae",
            function="#8250df",
            class_name="#953800",
            operator="#cf222e",
            punctuation="#24292f",
            line_number="#6e7781",
            line_number_background="#f6f8fa",
            window_controls=("#ff5f56", "#ffbd2e", "#27c93f"),
            selection="#b4d5fe",
            cursor="#24292f",
            title_bar="#f6f8fa",
            title_text="#24292f",
        ),
        "nord": Theme(
            name="nord",
            background="#2e3440",
            foreground="#d8dee9",
            comment="#4c566a",
            keyword="#81a1c1",
            string="#a3be8c",
            number="#b48ead",
            function="#88c0d0",
            class_name="#8fbcbb",
            operator="#81a1c1",
            punctuation="#d8dee9",
            line_number="#4c566a",
            line_number_background="#2e3440",
            window_controls=("#bf616a", "#ebcb8b", "#a3be8c"),
            selection="#434c5e",
            cursor="#d8dee9",
            title_bar="#3b4252",
            title_text="#d8dee9",
        ),
        "solarized-dark": Theme(
            name="solarized-dark",
            background="#002b36",
            foreground="#839496",
            comment="#586e75",
            keyword="#cb4b16",
            string="#2aa198",
            number="#d33682",
            function="#268bd2",
            class_name="#b58900",
            operator="#cb4b16",
            punctuation="#839496",
            line_number="#586e75",
            line_number_background="#002b36",
            window_controls=("#dc322f", "#b58900", "#859900"),
            selection="#073642",
            cursor="#839496",
            title_bar="#073642",
            title_text="#839496",
        ),
        "one-dark": Theme(
            name="one-dark",
            background="#282c34",
            foreground="#abb2bf",
            comment="#5c6370",
            keyword="#c678dd",
            string="#98c379",
            number="#d19a66",
            function="#61afef",
            class_name="#e5c07b",
            operator="#c678dd",
            punctuation="#abb2bf",
            line_number="#495162",
            line_number_background="#282c34",
            window_controls=("#e06c75", "#d19a66", "#98c379"),
            selection="#3e4451",
            cursor="#528bff",
            title_bar="#21252b",
            title_text="#abb2bf",
        ),
        "material": Theme(
            name="material",
            background="#263238",
            foreground="#eeffff",
            comment="#546e7a",
            keyword="#c792ea",
            string="#c3e88d",
            number="#f78c6c",
            function="#82aaff",
            class_name="#ffcb6b",
            operator="#c792ea",
            punctuation="#eeffff",
            line_number="#37474f",
            line_number_background="#263238",
            window_controls=("#ff5370", "#ffcb6b", "#c3e88d"),
            selection="#3c4c55",
            cursor="#eeffff",
            title_bar="#1e272c",
            title_text="#eeffff",
        ),
        "tokyo-night": Theme(
            name="tokyo-night",
            background="#1a1b26",
            foreground="#a9b1d6",
            comment="#565f89",
            keyword="#bb9af7",
            string="#9ece6a",
            number="#ff9e64",
            function="#7aa2f7",
            class_name="#e0af68",
            operator="#bb9af7",
            punctuation="#a9b1d6",
            line_number="#565f89",
            line_number_background="#1a1b26",
            window_controls=("#f7768e", "#e0af68", "#9ece6a"),
            selection="#283457",
            cursor="#a9b1d6",
            title_bar="#16161e",
            title_text="#a9b1d6",
        ),
        "catppuccin": Theme(
            name="catppuccin",
            background="#1e1e2e",
            foreground="#cdd6f4",
            comment="#6c7086",
            keyword="#cba6f7",
            string="#a6e3a1",
            number="#fab387",
            function="#89b4fa",
            class_name="#f9e2af",
            operator="#cba6f7",
            punctuation="#cdd6f4",
            line_number="#6c7086",
            line_number_background="#1e1e2e",
            window_controls=("#f38ba8", "#fab387", "#a6e3a1"),
            selection="#313244",
            cursor="#cdd6f4",
            title_bar="#181825",
            title_text="#cdd6f4",
        ),
    }
    
    def __init__(self) -> None:
        """Initialize theme manager."""
        self._themes: Dict[str, Theme] = dict(self.BUILTIN_THEMES)
        self._custom_themes: Dict[str, Theme] = {}
    
    def get_theme(self, name: str) -> Theme:
        """Get a theme by name."""
        if name in self._custom_themes:
            return self._custom_themes[name]
        if name in self._themes:
            return self._themes[name]
        
        # Try to get from pygments
        try:
            pygments_style = get_style_by_name(name)
            return self._convert_pygments_style(name, pygments_style)
        except Exception:
            raise ValueError(f"Theme '{name}' not found")
    
    def list_themes(self) -> list[str]:
        """List all available theme names."""
        builtin = list(self._themes.keys())
        custom = list(self._custom_themes.keys())
        return sorted(set(builtin + custom))
    
    def add_theme(self, theme: Theme) -> None:
        """Add a custom theme."""
        self._custom_themes[theme.name] = theme
    
    def _convert_pygments_style(self, name: str, style: type[Style]) -> Theme:
        """Convert a Pygments style to a Theme."""
        # Default colors
        bg = "#282c34"
        fg = "#abb2bf"
        
        # Try to extract colors from style
        styles = getattr(style, 'styles', {})
        
        return Theme(
            name=name,
            background=bg,
            foreground=fg,
            comment=str(styles.get(Comment, "#5c6370")),
            keyword=str(styles.get(Keyword, "#c678dd")),
            string=str(styles.get(String, "#98c379")),
            number=str(styles.get(Number, "#d19a66")),
            function=str(styles.get(Name.Function, "#61afef")),
            class_name=str(styles.get(Name.Class, "#e5c07b")),
            operator=str(styles.get(Operator, "#c678dd")),
            punctuation=str(styles.get(Punctuation, "#abb2bf")),
            line_number="#495162",
            line_number_background=bg,
            window_controls=("#ff5f56", "#ffbd2e", "#27c93f"),
            selection="#3e4451",
            cursor="#528bff",
            title_bar="#21252b",
            title_text=fg,
        )
