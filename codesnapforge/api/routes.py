"""API routes for CodeSnapForge."""

import io
import base64
from typing import Optional
from pathlib import Path

from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel, Field

from ..core.generator import CodeImageGenerator
from ..core.config import Config, WindowStyle
from ..core.themes import ThemeManager

router = APIRouter()


class GenerateRequest(BaseModel):
    """Request model for code image generation."""
    code: str = Field(..., description="Source code to render")
    language: Optional[str] = Field(None, description="Programming language")
    filename: Optional[str] = Field(None, description="Filename for display")
    theme: str = Field("dracula", description="Color theme")
    width: int = Field(800, ge=200, le=2000, description="Image width")
    window_style: str = Field("macos", description="Window style")
    show_line_numbers: bool = Field(True, description="Show line numbers")
    font_size: int = Field(14, ge=8, le=32, description="Font size")
    format: str = Field("png", description="Output format")


class GenerateResponse(BaseModel):
    """Response model for code image generation."""
    success: bool
    image_base64: Optional[str] = None
    filename: Optional[str] = None
    error: Optional[str] = None


@router.get("/health")
async def health_check() -> dict:
    """Health check endpoint."""
    return {"status": "healthy", "version": "1.0.0"}


@router.get("/themes")
async def list_themes() -> dict:
    """List all available themes."""
    theme_manager = ThemeManager()
    themes = theme_manager.list_themes()
    
    theme_info = []
    for theme_name in themes:
        try:
            theme = theme_manager.get_theme(theme_name)
            theme_info.append({
                "name": theme_name,
                "background": theme.background,
                "foreground": theme.foreground,
            })
        except Exception:
            theme_info.append({"name": theme_name})
    
    return {"themes": theme_info}


@router.post("/generate", response_model=GenerateResponse)
async def generate_image(request: GenerateRequest) -> GenerateResponse:
    """Generate an image from code."""
    try:
        # Map window style string to enum
        style_map = {
            "macos": WindowStyle.MACOS,
            "windows": WindowStyle.WINDOWS,
            "linux": WindowStyle.LINUX,
            "minimal": WindowStyle.MINIMAL,
            "none": WindowStyle.NONE,
        }
        window_style = style_map.get(request.window_style.lower(), WindowStyle.MACOS)
        
        # Create configuration
        config = Config(
            width=request.width,
            font_size=request.font_size,
            window_style=window_style,
            show_line_numbers=request.show_line_numbers,
            theme_name=request.theme,
            output_format=request.format,
        )
        
        # Generate image
        generator = CodeImageGenerator(config)
        img = generator.generate(
            code=request.code,
            language=request.language,
            filename=request.filename,
        )
        
        # Convert to base64
        buffer = io.BytesIO()
        if request.format.lower() == 'png':
            img.save(buffer, format='PNG')
            mime_type = 'image/png'
        else:
            # Convert to RGB for JPEG
            rgb_img = img.convert('RGB')
            rgb_img.save(buffer, format='JPEG', quality=95)
            mime_type = 'image/jpeg'
        
        buffer.seek(0)
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        
        return GenerateResponse(
            success=True,
            image_base64=f"data:{mime_type};base64,{image_base64}",
            filename=f"codesnap.{request.format}"
        )
        
    except Exception as e:
        return GenerateResponse(
            success=False,
            error=str(e)
        )


@router.post("/generate/file")
async def generate_from_file(
    file: UploadFile = File(..., description="Source code file"),
    theme: str = Form("dracula"),
    width: int = Form(800),
    window_style: str = Form("macos"),
    show_line_numbers: bool = Form(True),
    font_size: int = Form(14),
    format: str = Form("png"),
) -> StreamingResponse:
    """Generate an image from an uploaded file."""
    try:
        # Read file content
        content = await file.read()
        code = content.decode('utf-8')
        
        # Auto-detect language from filename
        language = None
        if file.filename:
            ext = Path(file.filename).suffix.lower()
            lang_map = {
                '.py': 'python',
                '.js': 'javascript',
                '.ts': 'typescript',
                '.jsx': 'jsx',
                '.tsx': 'tsx',
                '.html': 'html',
                '.css': 'css',
                '.java': 'java',
                '.go': 'go',
                '.rs': 'rust',
                '.cpp': 'cpp',
                '.c': 'c',
                '.cs': 'csharp',
                '.php': 'php',
                '.rb': 'ruby',
                '.swift': 'swift',
                '.json': 'json',
                '.xml': 'xml',
                '.yaml': 'yaml',
                '.sql': 'sql',
                '.sh': 'bash',
                '.md': 'markdown',
            }
            language = lang_map.get(ext)
        
        # Map window style
        style_map = {
            "macos": WindowStyle.MACOS,
            "windows": WindowStyle.WINDOWS,
            "linux": WindowStyle.LINUX,
            "minimal": WindowStyle.MINIMAL,
            "none": WindowStyle.NONE,
        }
        window_style_enum = style_map.get(window_style.lower(), WindowStyle.MACOS)
        
        # Create configuration
        config = Config(
            width=width,
            font_size=font_size,
            window_style=window_style_enum,
            show_line_numbers=show_line_numbers,
            theme_name=theme,
            output_format=format,
        )
        
        # Generate image
        generator = CodeImageGenerator(config)
        img = generator.generate(
            code=code,
            language=language,
            filename=file.filename,
        )
        
        # Convert to bytes
        buffer = io.BytesIO()
        if format.lower() == 'png':
            img.save(buffer, format='PNG')
            media_type = 'image/png'
        else:
            rgb_img = img.convert('RGB')
            rgb_img.save(buffer, format='JPEG', quality=95)
            media_type = 'image/jpeg'
        
        buffer.seek(0)
        
        return StreamingResponse(
            buffer,
            media_type=media_type,
            headers={
                "Content-Disposition": f"attachment; filename=codesnap.{format}"
            }
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
