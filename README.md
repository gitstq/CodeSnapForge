<div align="center">

# 🎨 CodeSnapForge

**A powerful and elegant code-to-image converter for developers**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![PyPI](https://img.shields.io/badge/PyPI-Coming%20Soon-orange.svg)](https://pypi.org)

[English](#english) | [简体中文](#简体中文) | [繁體中文](#繁體中文)

</div>

---

## 🌐 Language Selection

- **[English](#english)** - English Documentation
- **[简体中文](#简体中文)** - 简体中文文档
- **[繁體中文](#繁體中文)** - 繁體中文文檔

---

<a name="english"></a>
# 🇺🇸 English

## 🎉 Introduction

CodeSnapForge is a powerful and elegant code-to-image converter designed specifically for developers. Transform your code snippets into beautiful, shareable images with customizable themes, fonts, and styling options.

### ✨ Key Features

- 🎨 **10 Built-in Themes** - Dracula, Monokai, GitHub Dark/Light, Nord, Solarized, One Dark, Material, Tokyo Night, Catppuccin
- 🖥️ **Multiple Window Styles** - macOS, Windows, Linux, Minimal, or None
- 📝 **Syntax Highlighting** - Support for 50+ programming languages
- 🎯 **Highly Customizable** - Adjustable width, font size, padding, line numbers
- 💻 **CLI Tool** - Command-line interface with rich output
- 🌐 **Web API** - RESTful API with FastAPI
- 🎨 **Web UI** - Interactive browser interface
- 📦 **Easy Installation** - pip installable Python package

### 🚀 Quick Start

#### Installation

```bash
pip install codesnapforge
```

#### CLI Usage

```bash
# Generate from file
codesnap mycode.py -o output.png

# With custom theme
codesnap mycode.js --theme monokai --width 900

# List available themes
codesnap themes

# Start web server
codesnap serve --port 8080
```

#### Python API

```python
from codesnapforge import CodeImageGenerator, Config

# Basic usage
generator = CodeImageGenerator()
img = generator.generate("print('Hello World')", language="python")
img.save("output.png")

# With custom configuration
config = Config(
    width=800,
    theme_name="dracula",
    window_style="macos",
    show_line_numbers=True
)
generator = CodeImageGenerator(config)
img = generator.generate(code, language="python")
```

### 📖 Detailed Usage

#### CLI Options

```bash
codesnap generate [OPTIONS] INPUT_FILE

Options:
  -o, --output PATH           Output image path
  -l, --language TEXT         Programming language
  -t, --theme TEXT           Color theme (default: dracula)
  -w, --width INTEGER        Image width (default: 800)
  -s, --window-style TEXT    Window style (macos/windows/linux/minimal/none)
  --line-numbers / --no-line-numbers  Show line numbers (default: True)
  -f, --font-size INTEGER    Font size (default: 14)
  --format TEXT              Output format (png/jpg)
```

#### Supported Languages

Python, JavaScript, TypeScript, HTML, CSS, Java, Go, Rust, C/C++, C#, PHP, Ruby, Swift, Kotlin, SQL, Bash, JSON, YAML, Markdown, and more!

### 💡 Design Philosophy

CodeSnapForge was created to solve a common developer pain point: sharing code snippets that look professional and beautiful. Whether you're writing blog posts, creating documentation, or sharing on social media, CodeSnapForge helps your code stand out.

### 📦 Building & Deployment

```bash
# Clone repository
git clone https://github.com/gitstq/CodeSnapForge.git
cd CodeSnapForge

# Install dependencies
pip install -r requirements.txt

# Install in development mode
pip install -e .

# Run tests
pytest tests/

# Build package
python -m build
```

### 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

<a name="简体中文"></a>
# 🇨🇳 简体中文

## 🎉 项目介绍

CodeSnapForge 是一款专为开发者打造的强大而优雅的代码转图片工具。将您的代码片段转换为精美的可分享图片，支持自定义主题、字体和样式选项。

### ✨ 核心特性

- 🎨 **10款内置主题** - Dracula、Monokai、GitHub Dark/Light、Nord、Solarized、One Dark、Material、Tokyo Night、Catppuccin
- 🖥️ **多种窗口样式** - macOS、Windows、Linux、极简、无
- 📝 **语法高亮** - 支持50+编程语言
- 🎯 **高度可定制** - 可调节宽度、字体大小、内边距、行号
- 💻 **CLI工具** - 带丰富输出的命令行界面
- 🌐 **Web API** - 基于FastAPI的RESTful API
- 🎨 **Web界面** - 交互式浏览器界面
- 📦 **易于安装** - 可通过pip安装的Python包

### 🚀 快速开始

#### 安装

```bash
pip install codesnapforge
```

#### CLI使用

```bash
# 从文件生成
codesnap mycode.py -o output.png

# 使用自定义主题
codesnap mycode.js --theme monokai --width 900

# 列出可用主题
codesnap themes

# 启动Web服务器
codesnap serve --port 8080
```

#### Python API

```python
from codesnapforge import CodeImageGenerator, Config

# 基础用法
generator = CodeImageGenerator()
img = generator.generate("print('Hello World')", language="python")
img.save("output.png")

# 自定义配置
config = Config(
    width=800,
    theme_name="dracula",
    window_style="macos",
    show_line_numbers=True
)
generator = CodeImageGenerator(config)
img = generator.generate(code, language="python")
```

### 📖 详细使用指南

#### CLI选项

```bash
codesnap generate [选项] 输入文件

选项:
  -o, --output PATH           输出图片路径
  -l, --language TEXT         编程语言
  -t, --theme TEXT           配色主题 (默认: dracula)
  -w, --width INTEGER        图片宽度 (默认: 800)
  -s, --window-style TEXT    窗口样式 (macos/windows/linux/minimal/none)
  --line-numbers / --no-line-numbers  显示行号 (默认: True)
  -f, --font-size INTEGER    字体大小 (默认: 14)
  --format TEXT              输出格式 (png/jpg)
```

#### 支持的语言

Python、JavaScript、TypeScript、HTML、CSS、Java、Go、Rust、C/C++、C#、PHP、Ruby、Swift、Kotlin、SQL、Bash、JSON、YAML、Markdown等50+种语言！

### 💡 设计理念

CodeSnapForge 旨在解决开发者的常见痛点：分享看起来专业且美观的代码片段。无论您是在撰写博客文章、创建文档还是在社交媒体上分享，CodeSnapForge 都能让您的代码脱颖而出。

### 📦 打包与部署

```bash
# 克隆仓库
git clone https://github.com/gitstq/CodeSnapForge.git
cd CodeSnapForge

# 安装依赖
pip install -r requirements.txt

# 开发模式安装
pip install -e .

# 运行测试
pytest tests/

# 构建包
python -m build
```

### 🤝 贡献指南

欢迎贡献！请随时提交Pull Request。

1. Fork 本仓库
2. 创建您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开 Pull Request

### 📄 开源协议

本项目采用 MIT 协议开源 - 查看 [LICENSE](LICENSE) 文件了解详情。

---

<a name="繁體中文"></a>
# 🇹🇼 繁體中文

## 🎉 專案介紹

CodeSnapForge 是一款專為開發者打造的強大而優雅的程式碼轉圖片工具。將您的程式碼片段轉換為精美的可分享圖片，支援自訂主題、字型和樣式選項。

### ✨ 核心特性

- 🎨 **10款內建主題** - Dracula、Monokai、GitHub Dark/Light、Nord、Solarized、One Dark、Material、Tokyo Night、Catppuccin
- 🖥️ **多種視窗樣式** - macOS、Windows、Linux、極簡、無
- 📝 **語法高亮** - 支援50+程式語言
- 🎯 **高度可自訂** - 可調節寬度、字型大小、內距、行號
- 💻 **CLI工具** - 帶豐富輸出的命令列介面
- 🌐 **Web API** - 基於FastAPI的RESTful API
- 🎨 **Web介面** - 互動式瀏覽器介面
- 📦 **易於安裝** - 可透過pip安裝的Python套件

### 🚀 快速開始

#### 安裝

```bash
pip install codesnapforge
```

#### CLI使用

```bash
# 從檔案生成
codesnap mycode.py -o output.png

# 使用自訂主題
codesnap mycode.js --theme monokai --width 900

# 列出可用主題
codesnap themes

# 啟動Web伺服器
codesnap serve --port 8080
```

#### Python API

```python
from codesnapforge import CodeImageGenerator, Config

# 基礎用法
generator = CodeImageGenerator()
img = generator.generate("print('Hello World')", language="python")
img.save("output.png")

# 自訂配置
config = Config(
    width=800,
    theme_name="dracula",
    window_style="macos",
    show_line_numbers=True
)
generator = CodeImageGenerator(config)
img = generator.generate(code, language="python")
```

### 📖 詳細使用指南

#### CLI選項

```bash
codesnap generate [選項] 輸入檔案

選項:
  -o, --output PATH           輸出圖片路徑
  -l, --language TEXT         程式語言
  -t, --theme TEXT           配色主題 (預設: dracula)
  -w, --width INTEGER        圖片寬度 (預設: 800)
  -s, --window-style TEXT    視窗樣式 (macos/windows/linux/minimal/none)
  --line-numbers / --no-line-numbers  顯示行號 (預設: True)
  -f, --font-size INTEGER    字型大小 (預設: 14)
  --format TEXT              輸出格式 (png/jpg)
```

#### 支援的語言

Python、JavaScript、TypeScript、HTML、CSS、Java、Go、Rust、C/C++、C#、PHP、Ruby、Swift、Kotlin、SQL、Bash、JSON、YAML、Markdown等50+種語言！

### 💡 設計理念

CodeSnapForge 旨在解決開發者的常見痛點：分享看起來專業且美觀的程式碼片段。無論您是在撰寫部落格文章、建立文件還是在社群媒體上分享，CodeSnapForge 都能讓您的程式碼脫穎而出。

### 📦 打包與部署

```bash
# 克隆倉庫
git clone https://github.com/gitstq/CodeSnapForge.git
cd CodeSnapForge

# 安裝依賴
pip install -r requirements.txt

# 開發模式安裝
pip install -e .

# 執行測試
pytest tests/

# 構建套件
python -m build
```

### 🤝 貢獻指南

歡迎貢獻！請隨時提交Pull Request。

1. Fork 本倉庫
2. 建立您的功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 開啟 Pull Request

### 📄 開源協議

本專案採用 MIT 協議開源 - 查看 [LICENSE](LICENSE) 檔案了解詳情。
