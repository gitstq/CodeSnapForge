"""Command-line interface for CodeSnapForge."""

import sys
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import box

from .core.generator import CodeImageGenerator
from .core.config import Config, WindowStyle
from .core.themes import ThemeManager

app = typer.Typer(
    name="codesnap",
    help="🎨 CodeSnapForge - Turn your code into beautiful images",
    add_completion=False,
)
console = Console()


def version_callback(value: bool) -> None:
    """Show version information."""
    if value:
        console.print("[bold cyan]CodeSnapForge[/bold cyan] [green]v1.0.0[/green]")
        console.print("A powerful and elegant code-to-image converter for developers")
        raise typer.Exit()


@app.callback()
def main(
    version: bool = typer.Option(
        None, "--version", "-v",
        callback=version_callback,
        is_eager=True,
        help="Show version information"
    ),
) -> None:
    """CodeSnapForge - Turn your code into beautiful images."""
    pass


@app.command(name="generate")
def generate_command(
    input_file: Path = typer.Argument(
        ...,
        help="Path to the source code file",
        exists=True,
        readable=True,
    ),
    output: Optional[Path] = typer.Option(
        None,
        "--output", "-o",
        help="Output image path (default: auto-generated)"
    ),
    language: Optional[str] = typer.Option(
        None,
        "--language", "-l",
        help="Programming language for syntax highlighting (auto-detected if not specified)"
    ),
    theme: str = typer.Option(
        "dracula",
        "--theme", "-t",
        help="Color theme for the code"
    ),
    width: int = typer.Option(
        800,
        "--width", "-w",
        help="Image width in pixels",
        min=200,
        max=2000
    ),
    window_style: WindowStyle = typer.Option(
        WindowStyle.MACOS,
        "--window-style", "-s",
        help="Window style (macos, windows, linux, minimal, none)"
    ),
    show_line_numbers: bool = typer.Option(
        True,
        "--line-numbers/--no-line-numbers",
        help="Show line numbers"
    ),
    font_size: int = typer.Option(
        14,
        "--font-size", "-f",
        help="Font size in pixels",
        min=8,
        max=32
    ),
    format: str = typer.Option(
        "png",
        "--format",
        help="Output format (png, jpg)"
    ),
) -> None:
    """Generate an image from a code file."""
    try:
        # Read input file
        code = input_file.read_text(encoding='utf-8')
        
        # Auto-detect language from extension if not specified
        if not language:
            ext = input_file.suffix.lower()
            lang_map = {
                '.py': 'python',
                '.js': 'javascript',
                '.ts': 'typescript',
                '.jsx': 'jsx',
                '.tsx': 'tsx',
                '.html': 'html',
                '.css': 'css',
                '.scss': 'scss',
                '.sass': 'sass',
                '.java': 'java',
                '.kt': 'kotlin',
                '.go': 'go',
                '.rs': 'rust',
                '.cpp': 'cpp',
                '.c': 'c',
                '.h': 'c',
                '.cs': 'csharp',
                '.php': 'php',
                '.rb': 'ruby',
                '.swift': 'swift',
                '.json': 'json',
                '.xml': 'xml',
                '.yaml': 'yaml',
                '.yml': 'yaml',
                '.sql': 'sql',
                '.sh': 'bash',
                '.bash': 'bash',
                '.zsh': 'zsh',
                '.ps1': 'powershell',
                '.md': 'markdown',
                '.dockerfile': 'docker',
                '.vue': 'vue',
                '.svelte': 'svelte',
            }
            language = lang_map.get(ext)
        
        # Create configuration
        config = Config(
            width=width,
            font_size=font_size,
            window_style=window_style,
            show_line_numbers=show_line_numbers,
            theme_name=theme,
            output_format=format,
        )
        
        # Generate output path if not specified
        if not output:
            output = input_file.with_suffix(f'.{format}')
        
        # Generate image
        with console.status("[bold green]Generating image..."):
            generator = CodeImageGenerator(config)
            generator.generate(
                code=code,
                language=language,
                filename=input_file.name,
                output_path=output
            )
        
        # Success message
        console.print(Panel(
            f"[bold green]✓ Image generated successfully![/bold green]\n\n"
            f"[cyan]Input:[/cyan] {input_file}\n"
            f"[cyan]Output:[/cyan] {output.absolute()}\n"
            f"[cyan]Theme:[/cyan] {theme}\n"
            f"[cyan]Language:[/cyan] {language or 'auto-detected'}",
            title="CodeSnapForge",
            border_style="green"
        ))
        
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)


@app.command(name="themes")
def themes_command() -> None:
    """List all available themes."""
    theme_manager = ThemeManager()
    themes = theme_manager.list_themes()
    
    table = Table(
        title="[bold cyan]Available Themes[/bold cyan]",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold magenta"
    )
    table.add_column("Theme Name", style="cyan")
    table.add_column("Preview", style="white")
    
    for theme_name in themes:
        try:
            theme = theme_manager.get_theme(theme_name)
            preview = (
                f"[on {theme.background}]{theme.comment} comment[/] "
                f"[on {theme.background}][{theme.keyword}]keyword[/] "
                f"[on {theme.background}][{theme.string}]string[/] "
                f"[on {theme.background}][{theme.function}]function[/]"
            )
            table.add_row(theme_name, preview)
        except Exception:
            table.add_row(theme_name, "[dim]Preview not available[/dim]")
    
    console.print(table)
    console.print(f"\n[dim]Use --theme <name> to select a theme[/dim]")


@app.command(name="serve")
def serve_command(
    host: str = typer.Option(
        "127.0.0.1",
        "--host", "-h",
        help="Host to bind the server to"
    ),
    port: int = typer.Option(
        8080,
        "--port", "-p",
        help="Port to run the server on",
        min=1,
        max=65535
    ),
) -> None:
    """Start the web server for CodeSnapForge."""
    try:
        from .api.server import start_server
        
        console.print(Panel(
            f"[bold cyan]🚀 Starting CodeSnapForge Server[/bold cyan]\n\n"
            f"[green]Server will be available at:[/green] http://{host}:{port}\n"
            f"[dim]Press Ctrl+C to stop[/dim]",
            border_style="cyan"
        ))
        
        start_server(host=host, port=port)
        
    except ImportError:
        console.print("[bold red]Error:[/bold red] API dependencies not installed.")
        console.print("[dim]Install with: pip install codesnapforge[api][/dim]")
        raise typer.Exit(1)
    except Exception as e:
        console.print(f"[bold red]Error:[/bold red] {e}")
        raise typer.Exit(1)


def main() -> None:
    """Entry point for the CLI."""
    app()


if __name__ == "__main__":
    main()
