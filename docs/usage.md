# 使用指南

## 基本用法

### 网页内容读取

```python
from autohelper.core.web_content_reader import WebContentReader

# 创建读取器实例
reader = WebContentReader()

# 读取当前页面内容
content = reader.read_current_page()
print(content)

# 获取当前页面标题和URL
page_info = reader.get_page_title_and_url()
print(f"标题: {page_info['title']}")
print(f"URL: {page_info['url']}")
```

### OCR 文字识别

```python
from autohelper.core.ocr_processor import OCRProcessor

# 创建OCR处理器
processor = OCRProcessor()

if processor.tesseract_available:
    # 从图像提取文字
    text = processor.extract_text_from_image("path/to/image.png")
    print(f"提取的文字: {text}")
    
    # 预处理图像以提高准确性
    processed_img = processor.preprocess_for_ocr("path/to/image.png")
```

### 浏览器自动化

```python
from autohelper.core.browser_controller import BrowserController

# 创建浏览器控制器
controller = BrowserController()

# 聚焦到特定标签页
success = controller.focus_tab("your-tab-id")

# 获取当前页面内容
content = controller.get_page_content()
```

## 高级用法

### 自动化引擎

```python
from autohelper.core.automation_engine import AutomationEngine

# 创建自动化引擎
engine = AutomationEngine()

# 添加一次性任务
def simple_task():
    print("执行简单任务")
    return "任务完成"

engine.add_task("simple_task", simple_task)

# 添加周期性任务（每60秒执行一次）
def periodic_task():
    print("执行周期性任务")
    return "周期性任务完成"

engine.add_task("periodic_task", periodic_task, interval=60)

# 执行一次性任务
result = engine.run_task_once(engine.tasks[0])

# 启动后台任务
engine.start_background_tasks()

# 停止后台任务
# engine.stop_background_tasks()
```

### 任务序列执行

```python
from autohelper.core.automation_engine import AutomationEngine

engine = AutomationEngine()

# 定义任务序列
tasks = [
    {
        'func': lambda: print("第一步"),
        'params': {},
        'delay': 1  # 1秒延迟
    },
    {
        'func': lambda x: print(f"第二步，参数: {x}"),
        'params': {'x': 42},
        'delay': 2  # 2秒延迟
    },
    {
        'func': lambda: print("第三步"),
        'params': {},
        'delay': 0
    }
]

# 按顺序执行任务序列
results = engine.execute_sequence(tasks)
```

### AI 集成

```python
from autohelper.ai.ai_connector import AIConnector

# 创建AI连接器（需要有效的API密钥）
connector = AIConnector(
    api_key="your-api-key",
    base_url="https://api.example.com/v1"
)

# 聊天补全
messages = [
    {"role": "user", "content": "请总结一下AutoHelper的功能"}
]
response = connector.chat_completion(messages)
if response:
    print(response['choices'][0]['message']['content'])
```

### 文件处理

```python
from autohelper.utils.file_handler import FileHandler

handler = FileHandler()

# 保存文本到文件
sample_text = "这是一个示例文本"
success = handler.save_to_file(sample_text, "output/sample.txt")

# 从文件读取文本
content = handler.read_from_file("output/sample.txt")
print(content)

# 保存JSON数据
data = {"name": "AutoHelper", "version": "0.1.0"}
success = handler.save_json(data, "output/config.json")

# 读取JSON数据
loaded_data = handler.read_json("output/config.json")
print(loaded_data)
```

### 日志记录

```python
from autohelper.utils.logger import Logger

# 创建日志记录器
logger = Logger("MyApp", "logs/app.log")

# 记录不同级别的日志
logger.debug("调试信息", module="main")
logger.info("一般信息", user="john_doe")
logger.warning("警告信息", action="proceed_with_caution")
logger.error("错误信息", error_code=500)
logger.critical("严重错误", emergency=True)
```

## 实际应用场景

### 自动化网页监控

```python
from autohelper.core.automation_engine import AutomationEngine
from autohelper.core.web_content_reader import WebContentReader

def monitor_website_changes():
    """监控网站变化的示例"""
    reader = WebContentReader()
    content = reader.read_current_page()
    
    # 保存当前内容
    from autohelper.utils.file_handler import FileHandler
    handler = FileHandler()
    handler.save_to_file(content, "temp/last_content.txt")
    
    # 可以在此处添加内容比较逻辑
    print(f"网站内容已监控，长度: {len(content)} 字符")
    return content

# 创建自动化引擎并添加监控任务
engine = AutomationEngine()
engine.add_task("website_monitor", monitor_website_changes, interval=300)  # 每5分钟
engine.start_background_tasks()
```

### 批量图像处理

```python
from autohelper.core.ocr_processor import OCRProcessor
from autohelper.utils.file_handler import FileHandler
import os

def batch_ocr_process(image_folder, output_folder):
    """批量OCR处理示例"""
    processor = OCRProcessor()
    handler = FileHandler()
    
    # 获取图像文件列表
    image_files = FileHandler.list_files(image_folder, ['.jpg', '.jpeg', '.png', '.bmp', '.tiff'])
    
    results = []
    for img_path in image_files:
        if processor.tesseract_available:
            text = processor.extract_text_from_image(img_path)
            
            # 保存提取的文本
            output_path = os.path.join(output_folder, 
                                     os.path.splitext(os.path.basename(img_path))[0] + ".txt")
            handler.save_to_file(text, output_path)
            
            results.append({
                "image": img_path,
                "output": output_path,
                "length": len(text)
            })
    
    return results
```

这些示例展示了 AutoHelper 的各种功能和使用方式。根据您的具体需求，您可以组合使用这些功能来创建强大的自动化解决方案。