"""
网页内容读取器模块
用于直接从网页获取内容
"""

import subprocess
import time


class WebContentReader:
    """
    网页内容读取器类
    通过Chrome开发者功能直接获取页面内容
    """
    
    def __init__(self):
        pass
    
    def read_from_url(self, url):
        """
        从指定URL读取页面内容
        :param url: 目标网页URL
        :return: 页面内容文本
        """
        script = f'''
        tell application "Google Chrome"
            activate
            delay 0.5
            open location "{url}"
            delay 3
            tell active tab of front window
                set page_content to execute javascript "document.body.innerText"
                return page_content
            end tell
        end tell
        '''
        
        try:
            result = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
            
            if result.returncode == 0:
                return result.stdout
            else:
                print(f"获取页面内容失败: {result.stderr}")
                return None
        except Exception as e:
            print(f"获取页面内容时出错: {e}")
            return None
    
    def read_current_page(self):
        """
        读取当前活动页面的内容
        :return: 页面内容文本
        """
        script = '''
        tell application "Google Chrome"
            activate
            delay 0.5
            tell active tab of front window
                set page_content to execute javascript "document.body.innerText"
                return page_content
            end tell
        end tell
        '''
        
        try:
            result = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
            
            if result.returncode == 0:
                return result.stdout
            else:
                print(f"获取页面内容失败: {result.stderr}")
                return None
        except Exception as e:
            print(f"获取页面内容时出错: {e}")
            return None
    
    def get_page_title_and_url(self):
        """
        获取当前页面的标题和URL
        :return: 包含标题和URL的字典
        """
        script = '''
        tell application "Google Chrome"
            activate
            delay 0.5
            tell active tab of front window
                set page_title to title
                set page_url to URL
                return "TITLE:" & page_title & "|URL:" & page_url
            end tell
        end tell
        '''
        
        try:
            result = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
            
            if result.returncode == 0:
                output = result.stdout
                if '|' in output:
                    parts = output.split('|')
                    title = parts[0][7:]  # remove 'TITLE:'
                    url = parts[1][4:]    # remove 'URL:'
                    
                    return {
                        'title': title,
                        'url': url
                    }
            else:
                print(f"获取页面信息失败: {result.stderr}")
                return None
        except Exception as e:
            print(f"获取页面信息时出错: {e}")
            return None


def example_usage():
    """
    示例用法
    """
    reader = WebContentReader()
    
    print("WebContentReader已初始化")
    print("可以读取网页内容和获取页面信息")


if __name__ == "__main__":
    example_usage()