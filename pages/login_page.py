# 导入 core 模块中的基础页面类
from core.base_page import BasePage
# 导入 config 模块中的配置类
from config.config import config
# 导入 Playwright 的 expect 方法，用于断言
from playwright.sync_api import expect


# 定义登录页面类，继承自基础页面类
class LoginPage(BasePage):
    """登录页面对象类 - 封装登录页面的所有元素和操作"""

    # 定义页面元素定位器（SauceDemo）
    # 用户名输入框定位器
    username_input = "#user-name"
    # 密码输入框定位器
    password_input = "#password"
    # 登录按钮定位器
    login_button = "#login-button"
    # 错误消息定位器
    error_message = "[data-test='error']"

    # 定义登录方法
    def login(self, username: str, password: str) -> None:
        """
        执行登录操作

        :param username: 用户名
        :param password: 密码
        """

        # 在用户名输入框中输入用户名
        self.input(self.username_input, username)
        # 在密码输入框中输入密码
        self.input(self.password_input, password)
        # 点击登录按钮
        self.click(self.login_button)

    # 定义判断登录成功的方法
    def is_login_success(self) -> bool:
        """
        判断是否登录成功

        :return: 登录成功返回 True，失败返回 False
        """
        # 等待 URL 包含 "inventory"，设置超时时间为10秒
        self.wait_for_url("inventory", timeout=10000)
        # 返回当前 URL 是否包含 "inventory"
        return "inventory" in self.page.url.lower()

    # 定义判断是否在登录页面的方法
    def is_login_page(self) -> bool:
        """
        判断是否在登录页面

        :return: 在登录页面返回 True，否则返回 False
        """
        # 返回登录按钮是否可见
        return self.is_visible(self.login_button)

    # 定义判断错误消息是否显示的方法
    def is_error_displayed(self) -> bool:
        """
        判断错误消息是否显示

        :return: 错误消息显示返回 True，否则返回 False
        """
        # 返回错误消息元素是否可见
        return self.is_visible(self.error_message)

    # 定义获取错误消息文本的方法
    def get_error_message(self) -> str:
        """
        获取错误消息文本

        :return: 错误消息文本内容
        """
        # 获取错误消息元素的文本内容
        return self.get_text(self.error_message)

    # 定义等待 URL 包含指定字符串的方法
    def wait_for_url(self, substring: str, timeout: float = 30):
        """
        等待 URL 包含指定字符串

        :param substring: 要等待的 URL 子字符串
        :param timeout: 超时时间（秒），默认为30秒
        """
        # 使用 Playwright 的 expect 方法等待 URL 匹配模式
        expect(self.page).to_have_url(f"**/{substring}**", timeout=timeout * 1000)
