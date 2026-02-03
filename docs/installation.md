# 安装指南

## 系统要求

- Python 3.8 或更高版本
- macOS, Linux, 或 Windows 操作系统
- 至少 500MB 可用磁盘空间

## 安装步骤

### 1. 安装 Python 依赖

```bash
pip install -r requirements.txt
```

### 2. 安装 OCR 支持 (可选但推荐)

#### macOS
```bash
# 安装 Homebrew (如果没有)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 安装 Tesseract
brew install tesseract tesseract-lang
```

#### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr tesseract-ocr-eng tesseract-ocr-chi-sim
```

#### Windows
1. 从 [Tesseract 官方 GitHub](https://github.com/UB-Mannheim/tesseract/wiki) 下载并安装
2. 将安装路径添加到系统 PATH 环境变量

### 3. 验证安装

```python
from autohelper.core.ocr_processor import OCRProcessor

# 检查 OCR 是否可用
processor = OCRProcessor()
print("OCR 可用:", processor.tesseract_available)
```

## 安装 AutoHelper

### 方法 1: 从源码安装
```bash
git clone https://github.com/yourusername/autohelper.git
cd autohelper
pip install -e .
```

### 方法 2: 从 PyPI 安装 (发布后)
```bash
pip install autohelper
```

## 故障排除

### OCR 不工作
- 确认 Tesseract 已正确安装
- 检查 PATH 环境变量包含 Tesseract 路径
- 重启终端或 IDE

### 浏览器自动化不工作
- 确认 Chrome 或 Chromium 已安装
- 检查辅助功能权限设置
- 确认 Chrome 开发者选项已启用

### 权限问题
在 macOS 上，可能需要为终端应用授予以下权限：
- 辅助功能 (Accessibility)
- 完全磁盘访问 (Full Disk Access)
- 屏幕录制 (Screen Recording)