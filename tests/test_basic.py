"""
AutoHelper 基础测试
测试核心功能模块
"""

import unittest
import tempfile
import os
from autohelper.core.web_content_reader import WebContentReader
from autohelper.core.browser_controller import BrowserController
from autohelper.core.ocr_processor import OCRProcessor
from autohelper.utils.file_handler import FileHandler
from autohelper.utils.logger import Logger


class TestWebContentReader(unittest.TestCase):
    """测试网页内容读取器"""
    
    def setUp(self):
        self.reader = WebContentReader()
    
    def test_initialization(self):
        """测试初始化"""
        self.assertIsNotNone(self.reader)
    
    def test_get_page_title_and_url_exists(self):
        """测试获取页面标题和URL方法存在"""
        self.assertTrue(hasattr(self.reader, 'get_page_title_and_url'))
        self.assertTrue(callable(getattr(self.reader, 'get_page_title_and_url')))
    
    def test_read_current_page_exists(self):
        """测试读取当前页面方法存在"""
        self.assertTrue(hasattr(self.reader, 'read_current_page'))
        self.assertTrue(callable(getattr(self.reader, 'read_current_page')))


class TestBrowserController(unittest.TestCase):
    """测试浏览器控制器"""
    
    def setUp(self):
        self.controller = BrowserController()
    
    def test_initialization(self):
        """测试初始化"""
        self.assertIsNotNone(self.controller)
    
    def test_focus_tab_method_exists(self):
        """测试聚焦标签页方法存在"""
        self.assertTrue(hasattr(self.controller, 'focus_tab'))
        self.assertTrue(callable(getattr(self.controller, 'focus_tab')))
    
    def test_get_page_content_method_exists(self):
        """测试获取页面内容方法存在"""
        self.assertTrue(hasattr(self.controller, 'get_page_content'))
        self.assertTrue(callable(getattr(self.controller, 'get_page_content')))


class TestOCRProcessor(unittest.TestCase):
    """测试OCR处理器"""
    
    def setUp(self):
        self.processor = OCRProcessor()
    
    def test_initialization(self):
        """测试初始化"""
        self.assertIsNotNone(self.processor)
    
    def test_extract_text_from_image_method_exists(self):
        """测试提取图像文字方法存在"""
        self.assertTrue(hasattr(self.processor, 'extract_text_from_image'))
        self.assertTrue(callable(getattr(self.processor, 'extract_text_from_image')))
    
    def test_preprocess_for_ocr_method_exists(self):
        """测试OCR预处理方法存在"""
        self.assertTrue(hasattr(self.processor, 'preprocess_for_ocr'))
        self.assertTrue(callable(getattr(self.processor, 'preprocess_for_ocr')))


class TestFileHandler(unittest.TestCase):
    """测试文件处理器"""
    
    def setUp(self):
        self.handler = FileHandler()
        self.test_content = "这是一个测试内容"
        self.test_data = {"test": "data", "number": 123}
    
    def test_save_and_read_file(self):
        """测试保存和读取文件"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as tmp:
            tmp_path = tmp.name
        
        # 保存文件
        success = self.handler.save_to_file(self.test_content, tmp_path)
        self.assertTrue(success)
        
        # 读取文件
        content = self.handler.read_from_file(tmp_path)
        self.assertEqual(content, self.test_content)
        
        # 清理
        os.unlink(tmp_path)
    
    def test_save_and_read_json(self):
        """测试保存和读取JSON"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.json') as tmp:
            tmp_path = tmp.name
        
        # 保存JSON
        success = self.handler.save_json(self.test_data, tmp_path)
        self.assertTrue(success)
        
        # 读取JSON
        data = self.handler.read_json(tmp_path)
        self.assertEqual(data, self.test_data)
        
        # 清理
        os.unlink(tmp_path)


class TestLogger(unittest.TestCase):
    """测试日志记录器"""
    
    def setUp(self):
        self.logger = Logger("TestLogger", "temp/test.log")
    
    def test_initialization(self):
        """测试初始化"""
        self.assertIsNotNone(self.logger)
        self.assertEqual(self.logger.name, "TestLogger")
    
    def test_logging_methods_exist(self):
        """测试日志方法存在"""
        methods = ['debug', 'info', 'warning', 'error', 'critical']
        for method in methods:
            self.assertTrue(hasattr(self.logger, method))
            self.assertTrue(callable(getattr(self.logger, method)))


def run_tests():
    """运行所有测试"""
    # 创建临时目录
    os.makedirs("temp", exist_ok=True)
    
    # 创建测试套件
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromModule(__import__('tests.test_basic', fromlist=['TestWebContentReader']))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # 输出测试结果
    print(f"\n测试结果: {result.testsRun} 个测试运行")
    print(f"失败: {len(result.failures)} 个")
    print(f"错误: {len(result.errors)} 个")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)