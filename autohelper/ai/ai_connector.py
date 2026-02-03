"""
AI连接器模块
用于连接各种AI服务
"""

import requests
import json
from typing import Optional, Dict, Any
from ..utils.logger import Logger


class AIConnector:
    """
    AI连接器类
    用于连接和使用各种AI服务
    """
    
    def __init__(self, api_key: Optional[str] = None, base_url: Optional[str] = None):
        """
        初始化AI连接器
        :param api_key: API密钥
        :param base_url: API基础URL
        """
        self.api_key = api_key
        self.base_url = base_url
        self.logger = Logger("AIConnector")
        
        # 请求头
        self.headers = {
            "Content-Type": "application/json"
        }
        if self.api_key:
            self.headers["Authorization"] = f"Bearer {self.api_key}"
    
    def set_api_key(self, api_key: str):
        """设置API密钥"""
        self.api_key = api_key
        self.headers["Authorization"] = f"Bearer {self.api_key}"
    
    def chat_completion(self, messages: list, model: str = "gpt-3.5-turbo", **kwargs) -> Optional[Dict[Any, Any]]:
        """
        聊天补全API调用
        :param messages: 消息列表
        :param model: 模型名称
        :param kwargs: 其他参数
        :return: API响应
        """
        if not self.base_url:
            self.logger.error("未设置API基础URL")
            return None
        
        url = f"{self.base_url}/chat/completions"
        
        payload = {
            "model": model,
            "messages": messages,
            **kwargs
        }
        
        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            
            result = response.json()
            self.logger.info(f"聊天补全请求成功", model=model, tokens=result.get('usage', {}).get('total_tokens', 0))
            
            return result
        except requests.exceptions.RequestException as e:
            self.logger.error(f"API请求失败: {e}", error=str(e))
            return None
        except json.JSONDecodeError as e:
            self.logger.error(f"响应解析失败: {e}", error=str(e))
            return None
    
    def text_completion(self, prompt: str, model: str = "text-davinci-003", **kwargs) -> Optional[Dict[Any, Any]]:
        """
        文本补全API调用
        :param prompt: 提示文本
        :param model: 模型名称
        :param kwargs: 其他参数
        :return: API响应
        """
        if not self.base_url:
            self.logger.error("未设置API基础URL")
            return None
        
        url = f"{self.base_url}/completions"
        
        payload = {
            "model": model,
            "prompt": prompt,
            **kwargs
        }
        
        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            
            result = response.json()
            self.logger.info(f"文本补全请求成功", model=model)
            
            return result
        except requests.exceptions.RequestException as e:
            self.logger.error(f"API请求失败: {e}", error=str(e))
            return None
        except json.JSONDecodeError as e:
            self.logger.error(f"响应解析失败: {e}", error=str(e))
            return None
    
    def embed_text(self, text: str, model: str = "text-embedding-ada-002") -> Optional[Dict[Any, Any]]:
        """
        文本嵌入API调用
        :param text: 要嵌入的文本
        :param model: 模型名称
        :return: API响应
        """
        if not self.base_url:
            self.logger.error("未设置API基础URL")
            return None
        
        url = f"{self.base_url}/embeddings"
        
        payload = {
            "model": model,
            "input": text
        }
        
        try:
            response = requests.post(url, headers=self.headers, json=payload)
            response.raise_for_status()
            
            result = response.json()
            self.logger.info(f"文本嵌入请求成功", model=model)
            
            return result
        except requests.exceptions.RequestException as e:
            self.logger.error(f"API请求失败: {e}", error=str(e))
            return None
        except json.JSONDecodeError as e:
            self.logger.error(f"响应解析失败: {e}", error=str(e))
            return None


def example_usage():
    """
    示例用法
    """
    # 注意：这只是示例，实际使用时需要有效的API密钥和基础URL
    connector = AIConnector(api_key="your-api-key", base_url="https://api.example.com/v1")
    
    # 示例：聊天补全
    # messages = [{"role": "user", "content": "你好，介绍一下自己"}]
    # response = connector.chat_completion(messages)
    # if response:
    #     print(response)
    
    print("AIConnector已初始化，等待有效的API凭据")


if __name__ == "__main__":
    example_usage()