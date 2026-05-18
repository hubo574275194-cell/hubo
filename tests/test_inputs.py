# 导入 pytest 测试框架
import pytest
# 导入 allure 测试报告库，用于生成漂亮的测试报告
import allure
# 导入登录页面对象，负责登录页面交互
from pages.login_page import LoginPage


# allure 装饰器：定义测试功能模块名称为"输入功能"
@allure.feature("输入功能")
# allure 装饰器：定义用户故事为"输入框操作"
@allure.story("输入框操作")
# 定义测试类，包含所有输入框相关的测试用例
class TestInputs:

    # allure 装饰器：定义测试用例标题为"清除输入框内容"
    @allure.title("清除输入框内容")
    # 定义测试方法：验证清除输入框内容功能
    def test_clear_input(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 在用户名输入框中输入测试文本
        login_page.input(login_page.username_input, "test")
        # 清除用户名输入框内容
        login_page.clear(login_page.username_input)
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 获取用户名输入框的当前值
        value = page.locator(login_page.username_input).input_value()
        # 断言：验证输入框内容已被清空
        assert value == "", "用户名输入框未清空"


# allure 装饰器：定义测试功能模块名称为"按钮功能"
@allure.feature("按钮功能")
# allure 装饰器：定义用户故事为"按钮状态"
@allure.story("按钮状态")
# 定义测试类，包含所有按钮状态相关的测试用例
class TestButtons:

    # allure 装饰器：定义测试用例标题为"登录按钮可见"
    @allure.title("登录按钮可见")
    # 定义测试方法：验证登录按钮可见性
    def test_login_button_visible(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 等待登录按钮可见，设置超时时间为5秒
        login_page.wait_for_selector(login_page.login_button, state="visible", timeout=5000)
        # 断言：验证登录按钮可见
        assert login_page.is_visible(login_page.login_button), "登录按钮不可见"

    # allure 装饰器：定义测试用例标题为"登录按钮可用"
    @allure.title("登录按钮可用")
    # 定义测试方法：验证登录按钮可用性
    def test_login_button_enabled(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 等待登录按钮可见，设置超时时间为5秒
        login_page.wait_for_selector(login_page.login_button, state="visible", timeout=5000)
        # 断言：验证登录按钮可用
        assert login_page.is_enabled(login_page.login_button), "登录按钮不可用"
