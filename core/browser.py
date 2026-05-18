# 导入 os 模块，用于文件路径操作
import os
# 导入 Playwright 的同步 API 模块
from playwright.sync_api import sync_playwright, Playwright, Browser, BrowserContext, Page
# 导入 typing 模块，用于类型提示
from typing import Optional
# 导入 config 模块中的配置类
from config.config import config


# 定义浏览器管理器类
class BrowserManager:
    """浏览器管理器类 - 负责管理 Playwright 浏览器的启动、操作和关闭"""

    # 初始化方法
    def __init__(self):
        """初始化浏览器管理器"""
        # Playwright 实例
        self.playwright: Optional[Playwright] = None
        # 浏览器实例
        self.browser: Optional[Browser] = None
        # 浏览器上下文实例
        self.context: Optional[BrowserContext] = None
        # 当前页面实例
        self.page: Optional[Page] = None

    # 定义启动 Playwright 方法
    def start(self):
        """启动 Playwright"""
        # 启动 Playwright
        self.playwright = sync_playwright().start()

    # 定义启动浏览器方法
    def launch(self, browser_type: str = "chromium", headless: bool = None):
        """
        启动浏览器实例
        
        :param browser_type: 浏览器类型，可选值：chromium（默认）、firefox、webkit
        :param headless: 是否以无头模式运行，默认为配置文件中的值
        """
        # 如果未指定 headless 参数，则从配置文件中获取
        if headless is None:
            headless = config.get("headless", False)
        
        # 根据浏览器类型启动相应的浏览器
        if browser_type == "chromium":
            self.browser = self.playwright.chromium.launch(headless=headless)
        elif browser_type == "firefox":
            self.browser = self.playwright.firefox.launch(headless=headless)
        elif browser_type == "webkit":
            self.browser = self.playwright.webkit.launch(headless=headless)
        else:
            # 如果指定的浏览器类型无效，抛出异常
            raise ValueError(f"不支持的浏览器类型: {browser_type}")

    # 定义创建浏览器上下文方法
    def new_context(self, **kwargs):
        """
        创建浏览器上下文
        
        :param kwargs: 可选参数，用于配置上下文（如 viewport、locale、permissions 等）
        """
        # 获取配置文件中的视口设置
        viewport = config.get("viewport", {"width": 1920, "height": 1080})
        
        # 创建浏览器上下文，合并配置和传入的参数
        self.context = self.browser.new_context(
            viewport=viewport,
            **kwargs
        )
        
        # 设置页面监听器
        self._setup_page_listeners()

    # 定义创建新页面方法
    def new_page(self) -> Page:
        """
        创建新页面
        
        :return: 创建的 Page 对象
        """
        # 创建新页面
        self.page = self.context.new_page()
        # 返回页面对象
        return self.page

    # 定义导航方法
    def goto(self, url: str, **kwargs):
        """
        导航到指定 URL
        
        :param url: 要导航的 URL
        :param kwargs: 可选参数（如 timeout、wait_until 等）
        """
        # 获取配置文件中的导航超时时间
        navigation_timeout = config.get("navigation_timeout", 30000)
        # 设置超时参数
        kwargs.setdefault("timeout", navigation_timeout)
        # 执行导航
        self.page.goto(url, **kwargs)

    # 定义设置页面监听器方法（私有方法）
    def _setup_page_listeners(self):
        """设置页面事件监听器"""
        # 如果上下文不存在，返回
        if not self.context:
            return
        
        # 监听页面上的控制台消息
        def on_console(message):
            # 打印控制台消息
            print(f"控制台消息: {message.text}")
        
        # 监听页面错误
        def on_page_error(error):
            # 打印页面错误
            print(f"页面错误: {error}")
        
        # 为上下文中的所有页面添加监听器
        self.context.on("page", lambda page: page.on("console", on_console))
        self.context.on("page", lambda page: page.on("pageerror", on_page_error))

    # 定义停止方法
    def stop(self):
        """停止浏览器和 Playwright"""
        # 如果页面存在，关闭页面
        if self.page:
            self.page.close()
        # 如果上下文存在，关闭上下文
        if self.context:
            self.context.close()
        # 如果浏览器存在，关闭浏览器
        if self.browser:
            self.browser.close()
        # 如果 Playwright 存在，停止 Playwright
        if self.playwright:
            self.playwright.stop()


# 定义快速启动浏览器的函数
def launch_browser(browser_type: str = "chromium", headless: bool = None) -> BrowserManager:
    """
    快速启动浏览器
    
    :param browser_type: 浏览器类型，可选值：chromium（默认）、firefox、webkit
    :param headless: 是否以无头模式运行
    :return: 浏览器管理器实例
    """
    # 创建浏览器管理器实例
    manager = BrowserManager()
    # 启动 Playwright
    manager.start()
    # 启动浏览器
    manager.launch(browser_type, headless)
    # 创建浏览器上下文
    manager.new_context()
    # 返回浏览器管理器实例
    return manager


# 定义启动浏览器并开启追踪的函数
def launch_browser_with_trace(trace_path: str = "trace.zip") -> BrowserManager:
    """
    启动浏览器并开启追踪（用于调试）
    
    :param trace_path: 追踪文件保存路径，默认为 "trace.zip"
    :return: 浏览器管理器实例
    """
    # 创建浏览器管理器实例
    manager = BrowserManager()
    # 启动 Playwright
    manager.start()
    # 启动浏览器
    manager.launch()
    # 创建带有追踪功能的浏览器上下文
    manager.context = manager.browser.new_context(
        record_video_dir="videos/",
        viewport=config.get("viewport", {"width": 1920, "height": 1080})
    )
    # 开始追踪
    manager.context.tracing.start(
        snapshots=True,
        screenshots=True
    )
    # 返回浏览器管理器实例
    return manager


# 定义保存追踪文件的函数
def save_trace(manager: BrowserManager, path: str = "trace.zip"):
    """
    保存追踪文件
    
    :param manager: 浏览器管理器实例
    :param path: 追踪文件保存路径，默认为 "trace.zip"
    """
    # 如果上下文存在，停止追踪并保存
    if manager.context:
        manager.context.tracing.stop(path=path)
