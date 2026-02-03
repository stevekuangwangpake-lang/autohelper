"""
OCR处理器模块
用于从图像中提取文字
"""

try:
    from PIL import Image
    import pytesseract
    import cv2
    import numpy as np
except ImportError:
    print("警告: 缺少OCR相关库，请安装: pip install pillow pytesseract opencv-python")


class OCRProcessor:
    """
    OCR处理器类
    从图像中提取文字内容
    """
    
    def __init__(self):
        # 验证tesseract是否可用
        try:
            pytesseract.get_tesseract_version()
            self.tesseract_available = True
        except:
            self.tesseract_available = False
            print("警告: Tesseract OCR不可用，请安装tesseract")
    
    def extract_text_from_image(self, image_path, lang='chi_sim+eng'):
        """
        从图像中提取文字
        :param image_path: 图像路径
        :param lang: 语言，默认中文+英文
        :return: 提取的文字内容
        """
        if not self.tesseract_available:
            return "OCR功能不可用，请安装tesseract"
        
        try:
            # 读取图像
            img = cv2.imread(image_path)
            
            # 预处理图像以提高OCR准确性
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # 应用阈值处理
            _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
            # 使用tesseract提取文字
            text = pytesseract.image_to_string(thresh, lang=lang)
            
            return text.strip()
        except Exception as e:
            print(f"OCR处理出错: {e}")
            return ""
    
    def preprocess_for_ocr(self, image_path):
        """
        预处理图像以提高OCR准确性
        """
        if not self.tesseract_available:
            return None
        
        try:
            img = cv2.imread(image_path)
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # 应用不同的预处理技术
            # 1. 高斯模糊去噪
            blurred = cv2.GaussianBlur(gray, (5, 5), 0)
            
            # 2. 形态学操作
            kernel = np.ones((1, 1), np.uint8)
            processed = cv2.morphologyEx(blurred, cv2.MORPH_CLOSE, kernel)
            
            return processed
        except Exception as e:
            print(f"图像预处理出错: {e}")
            return None


def example_usage():
    """
    示例用法
    """
    processor = OCRProcessor()
    
    if processor.tesseract_available:
        print("OCR处理器已初始化")
        print("支持中文和英文文字识别")
    else:
        print("OCR功能不可用")


if __name__ == "__main__":
    example_usage()