# API 参考

## 核心模块

### WebContentReader

网页内容读取器类，提供直接访问网页内容的功能。

#### `__init__(self)`
初始化网页内容读取器。

#### `read_from_url(self, url)`
从指定URL读取页面内容。

- **参数**: 
  - `url` (str): 目标网页URL
- **返回**: 页面内容文本 (str or None)

#### `read_current_page(self)`
读取当前活动页面的内容。

- **返回**: 页面内容文本 (str or None)

#### `get_page_title_and_url(self)`
获取当前页面的标题和URL。

- **返回**: 包含标题和URL的字典 (dict or None)
  ```python
  {
    "title": "页面标题",
    "url": "页面URL"
  }
  ```

### BrowserController

浏览器控制器类，提供浏览器自动化功能。

#### `__init__(self)`
初始化浏览器控制器。

#### `focus_tab(self, tab_id)`
聚焦到指定标签页。

- **参数**: 
  - `tab_id` (str): 标签页ID
- **返回**: 操作是否成功 (bool)

#### `get_page_content(self)`
获取当前页面内容。

- **返回**: 页面内容文本 (str or None)

### OCRProcessor

OCR处理器类，提供图像文字识别功能。

#### `__init__(self)`
初始化OCR处理器。

#### `extract_text_from_image(self, image_path, lang='chi_sim+eng')`
从图像中提取文字。

- **参数**: 
  - `image_path` (str): 图像路径
  - `lang` (str): 语言，默认中文+英文
- **返回**: 提取的文字内容 (str)

#### `preprocess_for_ocr(self, image_path)`
预处理图像以提高OCR准确性。

- **参数**: 
  - `image_path` (str): 图像路径
- **返回**: 预处理后的图像 (numpy.ndarray or None)

### AutomationEngine

自动化引擎类，提供任务调度和执行功能。

#### `__init__(self)`
初始化自动化引擎。

#### `add_task(self, name, func, params=None, interval=0)`
添加自动化任务。

- **参数**: 
  - `name` (str): 任务名称
  - `func` (Callable): 执行函数
  - `params` (dict): 函数参数
  - `interval` (int): 执行间隔（秒），0表示只执行一次

#### `remove_task(self, name)`
移除自动化任务。

- **参数**: 
  - `name` (str): 任务名称

#### `run_task_once(self, task)`
执行单次任务。

- **参数**: 
  - `task` (AutomationTask): 任务对象
- **返回**: 任务执行结果 (Any)

#### `start_background_tasks(self)`
启动后台任务。

#### `stop_background_tasks(self)`
停止后台任务。

#### `execute_sequence(self, tasks)`
按顺序执行任务序列。

- **参数**: 
  - `tasks` (List[dict]): 任务序列列表
- **返回**: 执行结果列表 (List[Any])

## AI 模块

### AIConnector

AI连接器类，提供与各种AI服务的连接功能。

#### `__init__(self, api_key=None, base_url=None)`
初始化AI连接器。

- **参数**: 
  - `api_key` (str): API密钥
  - `base_url` (str): API基础URL

#### `set_api_key(self, api_key)`
设置API密钥。

- **参数**: 
  - `api_key` (str): API密钥

#### `chat_completion(self, messages, model="gpt-3.5-turbo", **kwargs)`
聊天补全API调用。

- **参数**: 
  - `messages` (list): 消息列表
  - `model` (str): 模型名称
  - `**kwargs`: 其他参数
- **返回**: API响应 (dict or None)

#### `text_completion(self, prompt, model="text-davinci-003", **kwargs)`
文本补全API调用。

- **参数**: 
  - `prompt` (str): 提示文本
  - `model` (str): 模型名称
  - `**kwargs`: 其他参数
- **返回**: API响应 (dict or None)

#### `embed_text(self, text, model="text-embedding-ada-002")`
文本嵌入API调用。

- **参数**: 
  - `text` (str): 要嵌入的文本
  - `model` (str): 模型名称
- **返回**: API响应 (dict or None)

## 工具模块

### FileHandler

文件处理器类，提供文件操作功能。

#### `save_to_file(content, file_path, encoding='utf-8')`
将内容保存到文件。

- **参数**: 
  - `content` (str): 要保存的内容
  - `file_path` (str): 文件路径
  - `encoding` (str): 文件编码，默认UTF-8
- **返回**: 保存是否成功 (bool)

#### `read_from_file(file_path, encoding='utf-8')`
从文件读取内容。

- **参数**: 
  - `file_path` (str): 文件路径
  - `encoding` (str): 文件编码，默认UTF-8
- **返回**: 文件内容 (str or None)

#### `save_json(data, file_path, encoding='utf-8')`
将JSON数据保存到文件。

- **参数**: 
  - `data` (dict): 要保存的JSON数据
  - `file_path` (str): 文件路径
  - `encoding` (str): 文件编码，默认UTF-8
- **返回**: 保存是否成功 (bool)

#### `read_json(file_path, encoding='utf-8')`
从文件读取JSON数据。

- **参数**: 
  - `file_path` (str): 文件路径
  - `encoding` (str): 文件编码，默认UTF-8
- **返回**: JSON数据 (dict or None)

#### `list_files(directory, extensions=None)`
列出目录中的文件。

- **参数**: 
  - `directory` (str): 目录路径
  - `extensions` (List[str]): 文件扩展名过滤器
- **返回**: 文件路径列表 (List[str])

### Logger

日志记录器类，提供日志记录功能。

#### `__init__(self, name="AutoHelper", log_file=None)`
初始化日志记录器。

- **参数**: 
  - `name` (str): 记录器名称
  - `log_file` (str): 日志文件路径

#### `debug(self, message, **kwargs)`
记录调试信息。

- **参数**: 
  - `message` (str): 日志消息
  - `**kwargs`: 附加信息

#### `info(self, message, **kwargs)`
记录一般信息。

- **参数**: 
  - `message` (str): 日志消息
  - `**kwargs`: 附加信息

#### `warning(self, message, **kwargs)`
记录警告信息。

- **参数**: 
  - `message` (str): 日志消息
  - `**kwargs`: 附加信息

#### `error(self, message, **kwargs)`
记录错误信息。

- **参数**: 
  - `message` (str): 日志消息
  - `**kwargs`: 附加信息

#### `critical(self, message, **kwargs)`
记录严重错误信息。

- **参数**: 
  - `message` (str): 日志消息
  - `**kwargs`: 附加信息

#### `set_level(self, level)`
设置日志级别。

- **参数**: 
  - `level` (LogLevel): 日志级别