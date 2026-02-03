"""
自动化引擎模块
提供高级自动化功能
"""

import time
import threading
from typing import Callable, Any, Dict, List
from ..utils.logger import Logger
from .browser_controller import BrowserController
from .web_content_reader import WebContentReader
from .ocr_processor import OCRProcessor


class AutomationTask:
    """
    自动化任务类
    """
    
    def __init__(self, name: str, func: Callable, params: Dict[str, Any] = None, interval: int = 0):
        """
        初始化自动化任务
        :param name: 任务名称
        :param func: 执行函数
        :param params: 函数参数
        :param interval: 执行间隔（秒），0表示只执行一次
        """
        self.name = name
        self.func = func
        self.params = params or {}
        self.interval = interval
        self.last_run = 0
        self.is_running = False
        self.thread = None


class AutomationEngine:
    """
    自动化引擎类
    提供任务调度和自动化执行功能
    """
    
    def __init__(self):
        self.tasks: List[AutomationTask] = []
        self.logger = Logger("AutomationEngine")
        self.browser_controller = BrowserController()
        self.web_reader = WebContentReader()
        self.ocr_processor = OCRProcessor()
    
    def add_task(self, name: str, func: Callable, params: Dict[str, Any] = None, interval: int = 0):
        """
        添加自动化任务
        :param name: 任务名称
        :param func: 执行函数
        :param params: 函数参数
        :param interval: 执行间隔（秒），0表示只执行一次
        """
        task = AutomationTask(name, func, params, interval)
        self.tasks.append(task)
        self.logger.info(f"添加自动化任务", task_name=name, interval=interval)
    
    def remove_task(self, name: str):
        """
        移除自动化任务
        :param name: 任务名称
        """
        self.tasks = [task for task in self.tasks if task.name != name]
        self.logger.info(f"移除自动化任务", task_name=name)
    
    def run_task_once(self, task: AutomationTask) -> Any:
        """
        执行单次任务
        :param task: 任务对象
        :return: 任务执行结果
        """
        try:
            self.logger.info(f"开始执行任务", task_name=task.name)
            result = task.func(**task.params)
            task.last_run = time.time()
            self.logger.info(f"任务执行完成", task_name=task.name)
            return result
        except Exception as e:
            self.logger.error(f"任务执行失败", task_name=task.name, error=str(e))
            return None
    
    def run_scheduled_tasks(self):
        """
        运行计划任务
        """
        current_time = time.time()
        for task in self.tasks:
            if task.interval > 0 and (current_time - task.last_run) >= task.interval:
                self.run_task_once(task)
    
    def start_background_tasks(self):
        """
        启动后台任务
        """
        for task in self.tasks:
            if task.interval > 0:
                task.is_running = True
                task.thread = threading.Thread(target=self._run_periodic_task, args=(task,))
                task.thread.start()
                self.logger.info(f"启动后台任务", task_name=task.name)
    
    def _run_periodic_task(self, task: AutomationTask):
        """
        运行周期性任务
        :param task: 任务对象
        """
        while task.is_running:
            try:
                current_time = time.time()
                if current_time - task.last_run >= task.interval:
                    self.run_task_once(task)
                time.sleep(min(task.interval, 1))  # 检查间隔
            except Exception as e:
                self.logger.error(f"后台任务出错", task_name=task.name, error=str(e))
                time.sleep(task.interval)  # 出错后等待完整间隔
    
    def stop_background_tasks(self):
        """
        停止后台任务
        """
        for task in self.tasks:
            task.is_running = False
            if task.thread:
                task.thread.join(timeout=2)
        self.logger.info("已停止所有后台任务")
    
    def execute_sequence(self, tasks: List[Dict[str, Any]]) -> List[Any]:
        """
        按顺序执行任务序列
        :param tasks: 任务序列列表，每个元素包含func和params
        :return: 执行结果列表
        """
        results = []
        for i, task_info in enumerate(tasks):
            func = task_info.get('func')
            params = task_info.get('params', {})
            
            if func:
                self.logger.info(f"执行序列任务", step=i+1, total=len(tasks))
                result = func(**params)
                results.append(result)
                
                # 如果有延时要求
                delay = task_info.get('delay', 0)
                if delay > 0:
                    time.sleep(delay)
        
        self.logger.info(f"任务序列执行完成", total=len(tasks))
        return results


def example_web_automation_task(browser_controller=None, web_reader=None):
    """
    示例：网页自动化任务
    """
    if browser_controller and web_reader:
        # 获取当前页面信息
        page_info = web_reader.get_page_title_and_url()
        if page_info:
            print(f"当前页面: {page_info['title']}")
            # 可以在这里添加更多操作
    else:
        print("浏览器控制器或网页读取器不可用")
    
    return "Web automation task completed"


def example_ocr_task(ocr_processor=None, image_path=""):
    """
    示例：OCR任务
    """
    if ocr_processor and image_path:
        if ocr_processor.tesseract_available:
            text = ocr_processor.extract_text_from_image(image_path)
            print(f"OCR提取文本长度: {len(text)} 字符")
            return text
        else:
            print("OCR功能不可用")
            return None
    else:
        print("需要提供OCR处理器和图像路径")
        return None


def example_usage():
    """
    示例用法
    """
    engine = AutomationEngine()
    
    # 添加一次性任务
    engine.add_task(
        "web_automation_example",
        example_web_automation_task,
        params={
            "browser_controller": engine.browser_controller,
            "web_reader": engine.web_reader
        }
    )
    
    # 添加周期性任务（每30秒执行一次）
    engine.add_task(
        "periodic_status_check",
        lambda: print(f"周期性检查: {time.strftime('%H:%M:%S')}"),
        interval=30
    )
    
    # 执行一次性任务
    engine.run_task_once(engine.tasks[0])
    
    print("自动化引擎示例完成")


if __name__ == "__main__":
    example_usage()