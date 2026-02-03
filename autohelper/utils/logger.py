"""
日志记录模块
用于记录应用程序的日志信息
"""

import os
import json
from datetime import datetime
from enum import Enum
from typing import Optional


class LogLevel(Enum):
    """
    日志级别枚举
    """
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class Logger:
    """
    日志记录器类
    提供不同级别的日志记录功能
    """
    
    def __init__(self, name: str = "AutoHelper", log_file: Optional[str] = None):
        """
        初始化日志记录器
        :param name: 记录器名称
        :param log_file: 日志文件路径，如果为None则只打印到控制台
        """
        self.name = name
        self.log_file = log_file
        self.default_level = LogLevel.INFO
        
        # 确保日志目录存在
        if log_file:
            directory = os.path.dirname(log_file)
            if directory:
                os.makedirs(directory, exist_ok=True)
    
    def _write_log(self, level: LogLevel, message: str, **kwargs):
        """
        写入日志的内部方法
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = {
            "timestamp": timestamp,
            "level": level.value,
            "logger": self.name,
            "message": message,
            "extra": kwargs if kwargs else None
        }
        
        # 格式化日志消息
        formatted_msg = f"[{timestamp}] {level.value} - {self.name} - {message}"
        if kwargs:
            formatted_msg += f" - Extra: {json.dumps(kwargs)}"
        
        # 打印到控制台
        print(formatted_msg)
        
        # 写入文件
        if self.log_file:
            try:
                with open(self.log_file, 'a', encoding='utf-8') as f:
                    f.write(json.dumps(log_entry, ensure_ascii=False) + '\n')
            except Exception as e:
                print(f"写入日志文件失败: {e}")
    
    def debug(self, message: str, **kwargs):
        """调试信息"""
        self._write_log(LogLevel.DEBUG, message, **kwargs)
    
    def info(self, message: str, **kwargs):
        """一般信息"""
        self._write_log(LogLevel.INFO, message, **kwargs)
    
    def warning(self, message: str, **kwargs):
        """警告信息"""
        self._write_log(LogLevel.WARNING, message, **kwargs)
    
    def error(self, message: str, **kwargs):
        """错误信息"""
        self._write_log(LogLevel.ERROR, message, **kwargs)
    
    def critical(self, message: str, **kwargs):
        """严重错误信息"""
        self._write_log(LogLevel.CRITICAL, message, **kwargs)
    
    def set_level(self, level: LogLevel):
        """设置日志级别"""
        self.default_level = level


def example_usage():
    """
    示例用法
    """
    # 创建日志记录器
    logger = Logger("ExampleLogger", "temp/example.log")
    
    # 记录不同级别的日志
    logger.debug("这是一个调试信息", module="example")
    logger.info("这是一个一般信息", user="test_user")
    logger.warning("这是一个警告信息", action="proceed_with_caution")
    logger.error("这是一个错误信息", error_code=500)
    logger.critical("这是一个严重错误信息", emergency=True)


if __name__ == "__main__":
    example_usage()