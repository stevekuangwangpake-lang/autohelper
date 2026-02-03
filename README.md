# AutoHelper - 智能自动化助手工具箱

AutoHelper 是一个强大的自动化助手工具箱，结合了多种现代技术，能够帮助用户自动化各种日常任务。

## 功能特性

- **网页内容读取**: 直接从网页获取内容，无需手动复制粘贴
- **OCR文字识别**: 从图片中提取文字信息
- **浏览器自动化**: 自动执行浏览器操作
- **AI集成**: 与AI平台交互，获取智能建议
- **自主学习**: 持续学习和改进能力
- **任务调度**: 自动化任务执行和调度
- **日志系统**: 完整的日志记录用于调试和监控

## 安装

```bash
pip install -r requirements.txt
```

注意：使用OCR功能需要安装Tesseract-OCR：
```bash
# macOS
brew install tesseract tesseract-lang

# Ubuntu/Debian
sudo apt-get install tesseract-ocr tesseract-ocr-eng tesseract-ocr-chi-sim

# Windows
# 从 https://github.com/UB-Mannheim/tesseract/wiki 下载安装
```

## 快速开始

```python
from autohelper.core.web_content_reader import WebContentReader
from autohelper.core.automation_engine import AutomationEngine

# 创建网页内容读取器实例
reader = WebContentReader()

# 读取当前页面内容
content = reader.read_current_page()
print(content)

# 获取当前页面标题和URL
page_info = reader.get_page_title_and_url()
print(f"标题: {page_info['title']}")
print(f"URL: {page_info['url']}")

# 创建自动化引擎
engine = AutomationEngine()

# 添加周期性任务
def status_check():
    print(f"状态检查时间 {time.strftime('%H:%M:%S')}")
    return "状态正常"

engine.add_task("status_check", status_check, interval=30)  # 每30秒执行一次
engine.start_background_tasks()
```

更多示例请参见 `examples/` 目录。

## 架构设计

```
autohelper/
├── README.md
├── README_EN.md
├── LICENSE
├── requirements.txt
├── setup.py
├── autohelper/
│   ├── __init__.py
│   ├── core/              # 核心功能模块
│   │   ├── __init__.py
│   │   ├── browser_controller.py     # 浏览器控制器
│   │   ├── ocr_processor.py        # OCR处理器
│   │   ├── web_content_reader.py   # 网页内容读取器
│   │   └── automation_engine.py    # 自动化引擎
│   ├── ai/                # AI集成模块
│   │   ├── __init__.py
│   │   └── ai_connector.py         # AI连接器
│   └── utils/             # 工具函数
│       ├── __init__.py
│       ├── file_handler.py         # 文件处理工具
│       └── logger.py               # 日志记录工具
├── examples/              # 使用示例
├── tests/                 # 测试代码
└── docs/                  # 文档
    ├── installation.md
    ├── usage.md
    └── api_reference.md
```

## 核心组件

### 1. 网页内容读取器
- 直接页面内容访问（首选方法）
- 截图文字提取（备用方法）
- 获取页面标题和URL

### 2. 浏览器控制器
- 标签页切换和管理
- 直接页面内容访问
- 浏览器自动化功能

### 3. OCR处理器
- 从图像中提取文字
- 为更好准确性预处理图像
- 支持多语言

### 4. 自动化引擎
- 任务调度和执行
- 后台任务管理
- 顺序任务执行

### 5. AI连接器
- 与各种AI服务集成
- 聊天补全API
- 文本嵌入功能

## 使用示例

### 网页内容读取
```python
from autohelper.core.web_content_reader import WebContentReader

reader = WebContentReader()
content = reader.read_current_page()
print(content)
```

### OCR处理
```python
from autohelper.core.ocr_processor import OCRProcessor

processor = OCRProcessor()
if processor.tesseract_available:
    text = processor.extract_text_from_image("path/to/image.png")
    print(text)
```

### 任务自动化
```python
from autohelper.core.automation_engine import AutomationEngine

engine = AutomationEngine()

# 添加周期性任务
engine.add_task(
    "daily_report",
    generate_daily_report,
    params={"recipient": "manager@company.com"},
    interval=86400  # 24小时（秒）
)

engine.start_background_tasks()
```

## 开发

### 运行测试
```bash
python -m pytest tests/
```

### 构建包
```bash
python setup.py sdist bdist_wheel
```

## 贡献

欢迎提交Issue和Pull Request来帮助改进项目。

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

MIT License - 详见 [LICENSE](LICENSE) 文件

## 致谢

- 感谢所有开源库的贡献者
- 感谢社区的支持和反馈