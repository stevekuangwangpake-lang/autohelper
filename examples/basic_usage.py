"""
AutoHelper 基础使用示例
展示如何使用AutoHelper的各种功能
"""

from autohelper.core.web_content_reader import WebContentReader
from autohelper.core.browser_controller import BrowserController
from autohelper.core.ocr_processor import OCRProcessor


def demo_web_content_reading():
    """
    演示网页内容读取功能
    """
    print("=== 网页内容读取演示 ===")
    
    reader = WebContentReader()
    
    # 获取当前页面信息
    page_info = reader.get_page_title_and_url()
    if page_info:
        print(f"当前页面标题: {page_info['title']}")
        print(f"当前页面URL: {page_info['url']}")
    
    # 读取当前页面内容
    content = reader.read_current_page()
    if content:
        print(f"页面内容长度: {len(content)} 字符")
        print(f"内容预览: {content[:200]}...")
    else:
        print("无法读取页面内容")


def demo_browser_control():
    """
    演示浏览器控制功能
    """
    print("\n=== 浏览器控制演示 ===")
    
    controller = BrowserController()
    
    print("浏览器控制器已初始化")
    print("可以使用controller.focus_tab()切换标签页")
    print("可以使用controller.get_page_content()获取页面内容")


def demo_ocr_processing():
    """
    演示OCR处理功能
    """
    print("\n=== OCR处理演示 ===")
    
    processor = OCRProcessor()
    
    if processor.tesseract_available:
        print("OCR功能可用")
        print("可以使用processor.extract_text_from_image()从图像中提取文字")
    else:
        print("OCR功能不可用，请安装tesseract")


def main():
    """
    主函数 - 运行所有演示
    """
    print("AutoHelper - 智能自动化助手工具箱演示")
    print("=" * 50)
    
    demo_web_content_reading()
    demo_browser_control()
    demo_ocr_processing()
    
    print("\n" + "=" * 50)
    print("演示完成！")
    print("有关更多使用方法，请参见文档。")


if __name__ == "__main__":
    main()