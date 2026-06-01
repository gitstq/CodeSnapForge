"""Basic usage examples for CodeSnapForge."""

from codesnapforge import CodeImageGenerator, Config, WindowStyle


def example_basic():
    """Basic usage example."""
    code = """
def hello_world():
    print("Hello, World!")
    
if __name__ == "__main__":
    hello_world()
"""
    
    generator = CodeImageGenerator()
    img = generator.generate(code, language="python")
    img.save("hello_world.png")
    print("✓ Saved: hello_world.png")


def example_with_config():
    """Example with custom configuration."""
    code = """
const greeting = "Hello, JavaScript!";
console.log(greeting);
"""
    
    config = Config(
        width=600,
        font_size=16,
        theme_name="monokai",
        window_style=WindowStyle.MACOS,
        show_line_numbers=True,
    )
    
    generator = CodeImageGenerator(config)
    img = generator.generate(code, language="javascript", filename="example.js")
    img.save("javascript_example.png")
    print("✓ Saved: javascript_example.png")


def example_different_themes():
    """Generate the same code with different themes."""
    code = """
class Calculator:
    def add(self, a, b):
        return a + b
    
    def multiply(self, a, b):
        return a * b
"""
    
    themes = ["dracula", "github-dark", "nord", "tokyo-night"]
    
    for theme in themes:
        config = Config(theme_name=theme, width=700)
        generator = CodeImageGenerator(config)
        img = generator.generate(code, language="python")
        img.save(f"theme_{theme}.png")
        print(f"✓ Saved: theme_{theme}.png")


def example_window_styles():
    """Generate with different window styles."""
    code = 'SELECT * FROM users WHERE active = true;'
    
    styles = [
        (WindowStyle.MACOS, "macos"),
        (WindowStyle.WINDOWS, "windows"),
        (WindowStyle.MINIMAL, "minimal"),
        (WindowStyle.NONE, "none"),
    ]
    
    for style, name in styles:
        config = Config(window_style=style, width=500)
        generator = CodeImageGenerator(config)
        img = generator.generate(code, language="sql")
        img.save(f"style_{name}.png")
        print(f"✓ Saved: style_{name}.png")


if __name__ == "__main__":
    print("🎨 CodeSnapForge Examples\n")
    
    print("1. Basic usage...")
    example_basic()
    
    print("\n2. Custom configuration...")
    example_with_config()
    
    print("\n3. Different themes...")
    example_different_themes()
    
    print("\n4. Window styles...")
    example_window_styles()
    
    print("\n✨ All examples completed!")
