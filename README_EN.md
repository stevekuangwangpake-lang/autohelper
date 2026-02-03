# AutoHelper - Intelligent Automation Assistant Toolkit

AutoHelper is a powerful automation assistant toolkit that combines modern technologies to help users automate various daily tasks.

## Features

- **Web Content Reading**: Directly retrieve content from web pages without manual copying and pasting
- **OCR Recognition**: Extract text information from images
- **Browser Automation**: Automatically perform browser operations
- **AI Integration**: Interact with AI platforms for intelligent suggestions
- **Self-Learning**: Continuous learning and improvement capabilities
- **Task Scheduling**: Automated task execution and scheduling
- **Logging System**: Comprehensive logging for debugging and monitoring

## Installation

```bash
pip install -r requirements.txt
```

Note: To use OCR functionality, you need to install Tesseract-OCR:

```bash
# macOS
brew install tesseract tesseract-lang

# Ubuntu/Debian
sudo apt-get install tesseract-ocr tesseract-ocr-eng tesseract-ocr-chi-sim

# Windows
# Download from https://github.com/UB-Mannheim/tesseract/wiki
```

## Quick Start

```python
from autohelper.core.web_content_reader import WebContentReader
from autohelper.core.automation_engine import AutomationEngine

# Create web content reader instance
reader = WebContentReader()

# Read current page content
content = reader.read_current_page()
print(content)

# Get current page title and URL
page_info = reader.get_page_title_and_url()
print(f"Title: {page_info['title']}")
print(f"URL: {page_info['url']}")

# Create automation engine
engine = AutomationEngine()

# Add a periodic task
def status_check():
    print(f"Status check at {time.strftime('%H:%M:%S')}")
    return "Status OK"

engine.add_task("status_check", status_check, interval=30)  # Run every 30 seconds
engine.start_background_tasks()
```

For more examples, see the `examples/` directory.

## Architecture

```
autohelper/
├── README.md
├── README_EN.md
├── LICENSE
├── requirements.txt
├── setup.py
├── autohelper/
│   ├── __init__.py
│   ├── core/                 # Core functionality modules
│   │   ├── __init__.py
│   │   ├── browser_controller.py     # Browser controller
│   │   ├── ocr_processor.py         # OCR processor
│   │   ├── web_content_reader.py    # Web content reader
│   │   └── automation_engine.py     # Automation engine
│   ├── ai/                   # AI integration modules
│   │   ├── __init__.py
│   │   └── ai_connector.py          # AI connector
│   └── utils/                # Utility functions
│       ├── __init__.py
│       ├── file_handler.py          # File handling utilities
│       └── logger.py               # Logging utilities
├── examples/                 # Usage examples
├── tests/                    # Test code
└── docs/                     # Documentation
    ├── installation.md
    ├── usage.md
    └── api_reference.md
```

## Core Components

### 1. Web Content Reader
- Direct access to webpage content (Primary)
- Extract text from screenshots (Backup)
- Retrieve page title and URL

### 2. Browser Controller
- Tab switching and management
- Direct page content access
- Browser automation capabilities

### 3. OCR Processor
- Text extraction from images
- Image preprocessing for better accuracy
- Support for multiple languages

### 4. Automation Engine
- Task scheduling and execution
- Background task management
- Sequential task execution

### 5. AI Connector
- Integration with various AI services
- Chat completion APIs
- Text embedding capabilities

## Usage Examples

### Web Content Reading
```python
from autohelper.core.web_content_reader import WebContentReader

reader = WebContentReader()
content = reader.read_current_page()
print(content)
```

### OCR Processing
```python
from autohelper.core.ocr_processor import OCRProcessor

processor = OCRProcessor()
if processor.tesseract_available:
    text = processor.extract_text_from_image("path/to/image.png")
    print(text)
```

### Task Automation
```python
from autohelper.core.automation_engine import AutomationEngine

engine = AutomationEngine()

# Add a periodic task
engine.add_task(
    "daily_report",
    generate_daily_report,
    params={"recipient": "manager@company.com"},
    interval=86400  # 24 hours in seconds
)

engine.start_background_tasks()
```

## Development

### Running Tests
```bash
python -m pytest tests/
```

### Building Package
```bash
python setup.py sdist bdist_wheel
```

## Contributing

We welcome contributions to improve the project.

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

MIT License - see the [LICENSE](LICENSE) file for details

## Acknowledgments

- Thanks to all contributors of open-source libraries
- Thanks to the community for support and feedback