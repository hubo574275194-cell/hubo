# 导入 os 模块，用于文件路径操作
import os
# 导入 datetime 模块，用于生成时间戳
from datetime import datetime


# 定义截图类
class Screenshot:
    """截图类 - 提供页面和元素的截图功能"""

    # 定义截图方法
    def capture(self, page, name: str = "", full_page: bool = False):
        """
        捕获页面截图
        
        :param page: Playwright 的 Page 对象
        :param name: 截图文件名（不含扩展名），默认为空（自动生成时间戳名称）
        :param full_page: 是否截取完整页面，默认为 False
        """
        # 生成截图文件名
        if not name:
            # 如果未指定名称，使用当前时间戳生成
            name = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 确保截图目录存在
        screenshot_dir = "reports/screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        
        # 生成截图文件路径
        screenshot_path = os.path.join(screenshot_dir, f"{name}.png")
        
        # 执行截图操作
        page.screenshot(path=screenshot_path, full_page=full_page)

    # 定义测试失败时截图的方法
    def capture_on_failure(self, page, test_name: str):
        """
        在测试失败时捕获截图
        
        :param page: Playwright 的 Page 对象
        :param test_name: 测试用例名称
        """
        # 生成失败截图文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        name = f"fail_{test_name}_{timestamp}"
        
        # 调用截图方法
        self.capture(page, name, full_page=True)

    # 定义捕获元素截图的方法
    def capture_element(self, page, locator: str, name: str = ""):
        """
        捕获指定元素的截图
        
        :param page: Playwright 的 Page 对象
        :param locator: 元素定位器
        :param name: 截图文件名（不含扩展名），默认为空（自动生成时间戳名称）
        """
        # 生成截图文件名
        if not name:
            # 如果未指定名称，使用当前时间戳生成
            name = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 确保截图目录存在
        screenshot_dir = "reports/screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        
        # 生成截图文件路径
        screenshot_path = os.path.join(screenshot_dir, f"element_{name}.png")
        
        # 获取元素定位器并执行截图
        element = page.locator(locator)
        element.screenshot(path=screenshot_path)

    # 定义捕获完整页面截图的方法
    def capture_full_page(self, page, name: str = ""):
        """
        捕获完整页面截图（包括滚动区域）
        
        :param page: Playwright 的 Page 对象
        :param name: 截图文件名（不含扩展名），默认为空（自动生成时间戳名称）
        """
        # 调用截图方法，指定截取完整页面
        self.capture(page, name, full_page=True)


# 定义截图函数
def take_screenshot(page, name: str = ""):
    """
    捕获页面截图（便捷函数）
    
    :param page: Playwright 的 Page 对象
    :param name: 截图文件名（不含扩展名）
    """
    # 创建截图实例并调用截图方法
    screenshot = Screenshot()
    screenshot.capture(page, name)


# 定义全页面截图函数
def take_full_screenshot(page, name: str = ""):
    """
    捕获完整页面截图（便捷函数）
    
    :param page: Playwright 的 Page 对象
    :param name: 截图文件名（不含扩展名）
    """
    # 创建截图实例并调用全页面截图方法
    screenshot = Screenshot()
    screenshot.capture_full_page(page, name)


# 定义元素截图函数
def take_element_screenshot(page, locator: str, name: str = ""):
    """
    捕获指定元素的截图（便捷函数）
    
    :param page: Playwright 的 Page 对象
    :param locator: 元素定位器
    :param name: 截图文件名（不含扩展名）
    """
    # 创建截图实例并调用元素截图方法
    screenshot = Screenshot()
    screenshot.capture_element(page, locator, name)
