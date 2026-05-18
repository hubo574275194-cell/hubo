# 导入 os 模块，用于文件路径操作
import os
# 导入 Playwright 的 sync_api 模块，用于同步 API
from playwright.sync_api import Page, Locator


# 定义基础页面类
class BasePage:
    """基础页面类 - 封装 Playwright Page 的常用操作，作为所有页面对象的基类"""

    # 初始化方法
    def __init__(self, page: Page):
        """
        初始化基础页面类
        
        :param page: Playwright 的 Page 对象
        """
        # 保存页面对象到实例属性
        self.page = page

    # 定义导航方法
    def navigate_to(self, url: str):
        """
        导航到指定 URL
        
        :param url: 要导航的 URL，可以是相对路径或绝对路径
        """
        # 导入配置类
        from config.config import config
        # 如果 URL 以 "/" 开头，则拼接基础 URL
        if url.startswith("/"):
            full_url = config.get("base_url") + url
        else:
            full_url = url
        # 导航到完整 URL
        self.page.goto(full_url)

    # 定义点击方法
    def click(self, locator: str):
        """
        点击指定元素
        
        :param locator: 元素定位器
        """
        self.page.click(locator)

    # 定义输入方法
    def input(self, locator: str, text: str):
        """
        在输入框中输入文本
        
        :param locator: 输入框元素定位器
        :param text: 要输入的文本内容
        """
        # 使用 fill 方法填充输入框
        self.page.fill(locator, text)

    # 定义清除输入框方法
    def clear(self, locator: str):
        """
        清除输入框内容
        
        :param locator: 输入框元素定位器
        """
        # 获取定位器对象
        element = self.page.locator(locator)
        # 清除输入框内容
        element.clear()

    # 定义获取文本方法
    def get_text(self, locator: str) -> str:
        """
        获取元素的文本内容
        
        :param locator: 元素定位器
        :return: 元素的文本内容
        """
        return self.page.locator(locator).text_content()

    # 定义判断元素是否可见的方法
    def is_visible(self, locator: str, timeout: float = 5) -> bool:
        """
        判断元素是否可见
        
        :param locator: 元素定位器
        :param timeout: 超时时间（秒），默认为5秒
        :return: 可见返回 True，否则返回 False
        """
        try:
            # 等待元素可见
            self.page.wait_for_selector(locator, state="visible", timeout=timeout * 1000)
            return True
        except:
            return False

    # 定义判断元素是否可用的方法
    def is_enabled(self, locator: str) -> bool:
        """
        判断元素是否可用（启用状态）
        
        :param locator: 元素定位器
        :return: 可用返回 True，否则返回 False
        """
        return self.page.locator(locator).is_enabled()

    # 定义等待元素方法
    def wait_for_selector(self, locator: str, state: str = "visible", timeout: float = 30):
        """
        等待元素达到指定状态
        
        :param locator: 元素定位器
        :param state: 要等待的状态，可选值：visible（可见）、hidden（隐藏）、attached（附加到DOM）、detached（从DOM分离）
        :param timeout: 超时时间（秒），默认为30秒
        """
        self.page.wait_for_selector(locator, state=state, timeout=timeout * 1000)

    # 定义等待 URL 方法
    def wait_for_url(self, url: str, timeout: float = 30):
        """
        等待页面 URL 匹配指定模式
        
        :param url: URL 模式，可以使用通配符 "*"
        :param timeout: 超时时间（秒），默认为30秒
        """
        self.page.wait_for_url(url, timeout=timeout * 1000)

    # 定义等待页面加载方法
    def wait_for_load_state(self, state: str = "load"):
        """
        等待页面加载完成
        
        :param state: 要等待的加载状态，可选值：load（页面加载完成）、domcontentloaded（DOM加载完成）、networkidle（网络空闲）
        """
        self.page.wait_for_load_state(state)

    # 定义获取当前 URL 方法
    def get_url(self) -> str:
        """
        获取当前页面的 URL
        
        :return: 当前页面的 URL
        """
        return self.page.url

    # 定义页面截图方法
    def screenshot(self, name: str, full_page: bool = False):
        """
        对页面进行截图
        
        :param name: 截图文件名（不含扩展名）
        :param full_page: 是否截取完整页面，默认为 False
        """
        # 定义截图保存目录
        screenshot_dir = "reports/screenshots"
        # 如果目录不存在，创建目录
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)
        # 生成截图文件路径
        screenshot_path = os.path.join(screenshot_dir, f"{name}.png")
        # 执行截图操作
        self.page.screenshot(path=screenshot_path, full_page=full_page)

    # 定义页面滚动方法
    def scroll_by(self, x: int, y: int):
        """
        滚动页面
        
        :param x: 水平滚动距离（像素）
        :param y: 垂直滚动距离（像素）
        """
        self.page.evaluate(f"window.scrollBy({x}, {y})")

    # 定义获取 Cookie 方法
    def get_cookies(self) -> list:
        """
        获取当前页面的所有 Cookie
        
        :return: Cookie 列表
        """
        return self.page.context.cookies()

    # 定义删除 Cookie 方法
    def delete_cookies(self):
        """删除当前页面的所有 Cookie"""
        self.page.context.clear_cookies()

    # 定义打开新标签页方法
    def new_tab(self, url: str = ""):
        """
        在新标签页中打开指定 URL
        
        :param url: 要打开的 URL，默认为空
        """
        # 在新标签页中打开 URL
        self.page.context.new_page()
        # 如果指定了 URL，则导航到该 URL
        if url:
            self.page.goto(url)

    # 定义统计元素数量方法
    def count(self, locator: str) -> int:
        """
        统计匹配指定定位器的元素数量
        
        :param locator: 元素定位器
        :return: 元素数量
        """
        return self.page.locator(locator).count()

    # 定义刷新页面方法
    def refresh(self):
        """刷新当前页面"""
        self.page.reload()

    # 定义获取页面标题方法
    def get_title(self) -> str:
        """
        获取当前页面的标题
        
        :return: 页面标题
        """
        return self.page.title()
