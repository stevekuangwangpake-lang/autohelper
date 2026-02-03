"""
文件处理工具模块
用于处理各种文件操作
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Optional


class FileHandler:
    """
    文件处理器类
    提供常用的文件操作功能
    """
    
    @staticmethod
    def save_to_file(content: str, file_path: str, encoding: str = 'utf-8') -> bool:
        """
        将内容保存到文件
        :param content: 要保存的内容
        :param file_path: 文件路径
        :param encoding: 文件编码，默认UTF-8
        :return: 保存是否成功
        """
        try:
            # 确保目录存在
            directory = os.path.dirname(file_path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            
            with open(file_path, 'w', encoding=encoding) as f:
                f.write(content)
            
            return True
        except Exception as e:
            print(f"保存文件失败: {e}")
            return False
    
    @staticmethod
    def read_from_file(file_path: str, encoding: str = 'utf-8') -> Optional[str]:
        """
        从文件读取内容
        :param file_path: 文件路径
        :param encoding: 文件编码，默认UTF-8
        :return: 文件内容，失败返回None
        """
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                return f.read()
        except Exception as e:
            print(f"读取文件失败: {e}")
            return None
    
    @staticmethod
    def save_json(data: dict, file_path: str, encoding: str = 'utf-8') -> bool:
        """
        将JSON数据保存到文件
        :param data: 要保存的JSON数据
        :param file_path: 文件路径
        :param encoding: 文件编码，默认UTF-8
        :return: 保存是否成功
        """
        try:
            # 确保目录存在
            directory = os.path.dirname(file_path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            
            with open(file_path, 'w', encoding=encoding) as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            return True
        except Exception as e:
            print(f"保存JSON文件失败: {e}")
            return False
    
    @staticmethod
    def read_json(file_path: str, encoding: str = 'utf-8') -> Optional[dict]:
        """
        从文件读取JSON数据
        :param file_path: 文件路径
        :param encoding: 文件编码，默认UTF-8
        :return: JSON数据，失败返回None
        """
        try:
            with open(file_path, 'r', encoding=encoding) as f:
                return json.load(f)
        except Exception as e:
            print(f"读取JSON文件失败: {e}")
            return None
    
    @staticmethod
    def list_files(directory: str, extensions: Optional[List[str]] = None) -> List[str]:
        """
        列出目录中的文件
        :param directory: 目录路径
        :param extensions: 文件扩展名过滤器，如 ['.txt', '.json']
        :return: 文件路径列表
        """
        try:
            path = Path(directory)
            if not path.exists() or not path.is_dir():
                return []
            
            files = []
            for file_path in path.iterdir():
                if file_path.is_file():
                    if extensions is None or file_path.suffix.lower() in extensions:
                        files.append(str(file_path))
            
            return sorted(files)
        except Exception as e:
            print(f"列出文件失败: {e}")
            return []


def example_usage():
    """
    示例用法
    """
    handler = FileHandler()
    
    # 示例：保存和读取文本文件
    sample_content = "这是一个示例内容"
    file_path = "temp/sample.txt"
    
    success = handler.save_to_file(sample_content, file_path)
    if success:
        content = handler.read_from_file(file_path)
        print(f"保存和读取成功: {content}")
    
    # 示例：保存和读取JSON文件
    sample_data = {"name": "AutoHelper", "version": "0.1.0"}
    json_path = "temp/sample.json"
    
    success = handler.save_json(sample_data, json_path)
    if success:
        data = handler.read_json(json_path)
        print(f"JSON保存和读取成功: {data}")


if __name__ == "__main__":
    example_usage()