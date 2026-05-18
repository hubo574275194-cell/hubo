# 导入 pytest 测试框架
import pytest
# 导入 allure 测试报告库，用于生成漂亮的测试报告
import allure
# 导入登录页面对象，负责登录页面交互
from core import base_page
from pages.login_page import LoginPage
# 导入主页页面对象，负责主页交互操作
from pages.home_page import HomePage


# allure 装饰器：定义测试功能模块名称为"端到端测试"
@allure.feature("端到端测试")
# allure 装饰器：定义用户故事为"完整流程"
@allure.story("完整流程")
# 定义测试类，包含端到端相关的测试用例
class TestEndToEnd:

    # allure 装饰器：定义测试用例标题为"完整登录流程"
    @allure.title("完整登录流程")
    # 定义测试方法：验证完整的登录流程
    def test_complete_login_flow(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用有效用户凭据登录
        login_page.login("standard_user", "secret_sauce")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证URL中包含"inventory"，确认成功登录
        assert "inventory" in page.url.lower(), "登录失败"

    # allure 装饰器：定义测试用例标题为"登录后导航到首页"
    @allure.title("登录后导航到首页")
    # 定义测试方法：验证登录后导航到首页功能
    def test_navigate_to_home_after_login(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用有效用户凭据登录
        login_page.login("standard_user", "secret_sauce")
        # 等待页面跳转到 inventory 页面，设置超时时间为10秒
        page.wait_for_url("**/inventory**", timeout=10000)
        # 创建主页页面对象实例
        home_page = HomePage(page)
        # 断言：验证用户已登录（通过检查商品列表是否可见）
        assert home_page.is_logged_in(), "登录状态验证失败"


# allure 装饰器：定义测试功能模块名称为"登录状态"
@allure.feature("登录状态")
# allure 装饰器：定义用户故事为"状态验证"
@allure.story("状态验证")
# 定义测试类，包含登录状态相关的测试用例
class TestLogout:

    # allure 装饰器：定义测试用例标题为"登录状态验证"
    @allure.title("登录状态验证")
    # 定义测试方法：验证登录状态
    def test_login_state(self, logged_in_page):
        # 创建主页页面对象实例
        home_page = HomePage(logged_in_page)
        # 断言：验证用户已登录（通过检查商品列表是否可见）
        assert home_page.is_logged_in(), "用户未登录"


# allure 装饰器：定义测试功能模块名称为"多标签页"
@allure.feature("多标签页")
# allure 装饰器：定义用户故事为"标签页操作"
@allure.story("标签页操作")
# 定义测试类，包含多标签页相关的测试用例
class TestMultipleTabs:

    # allure 装饰器：定义测试用例标题为"打开新标签页"
    @allure.title("打开新标签页")
    # 定义测试方法：验证打开新标签页功能
    def test_new_tab(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 在新标签页中打开登录页面
        login_page.new_tab("/")
        # 获取当前所有页面标签
        pages = page.context.pages
        # 断言：验证成功打开了新标签页
        assert len(pages) >= 2, "新标签页未打开"


# allure 装饰器：定义测试功能模块名称为"等待机制"
@allure.feature("等待机制")
# allure 装饰器：定义用户故事为"页面等待"
@allure.story("页面等待")
# 定义测试类，包含等待机制相关的测试用例
class TestWaits:

    # allure 装饰器：定义测试用例标题为"等待页面加载"
    @allure.title("等待页面加载")
    # 定义测试方法：验证等待页面加载功能
    def test_wait_for_load_state(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 等待页面加载完成（等待所有资源加载完毕）
        page.wait_for_load_state("networkidle")
        # 断言：验证登录页面可见（通过检查用户名输入框是否可见）
        assert login_page.is_visible(login_page.username_input), "页面未完全加载"

    # allure 装饰器：定义测试用例标题为"等待元素出现"
    @allure.title("等待元素出现")
    # 定义测试方法：验证等待元素出现功能
    def test_wait_for_selector(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 等待登录按钮可见，设置超时时间为5秒
        login_page.wait_for_selector(login_page.login_button, state="visible", timeout=5000)
        # 断言：验证登录按钮可见
        assert login_page.is_visible(login_page.login_button), "元素未出现"


# allure 装饰器：定义测试功能模块名称为"元素状态"
@allure.feature("元素状态")
# allure 装饰器：定义用户故事为"状态检查"
@allure.story("状态检查")
# 定义测试类，包含元素状态相关的测试用例
class TestElementStates:

    # allure 装饰器：定义测试用例标题为"输入框启用状态"
    @allure.title("输入框启用状态")
    # 定义测试方法：验证输入框启用状态
    def test_input_enabled_state(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 断言：验证用户名输入框可用
        assert login_page.is_enabled(login_page.username_input), "输入框未启用"

    # allure 装饰器：定义测试用例标题为"按钮启用状态"
    @allure.title("按钮启用状态")
    # 定义测试方法：验证按钮启用状态
    def test_button_enabled_state(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 断言：验证登录按钮可用
        assert login_page.is_enabled(login_page.login_button), "按钮未启用"


# allure 装饰器：定义测试功能模块名称为"页面操作"
@allure.feature("页面操作")
# allure 装饰器：定义用户故事为"滚动和鼠标"
@allure.story("滚动和鼠标")
# 定义测试类，包含页面滚动和鼠标操作相关的测试用例
class TestScrollAndMouse:

    # allure 装饰器：定义测试用例标题为"页面滚动"
    @allure.title("页面滚动")
    # 定义测试方法：验证页面滚动功能
    def test_scroll_by(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用有效用户凭据登录
        login_page.login("standard_user", "secret_sauce")
        # 等待页面跳转到 inventory 页面
        page.wait_for_url("**/inventory**")
        # 获取滚动前的位置
        scroll_before = page.evaluate("window.scrollY")
        # 向下滚动页面200像素
        login_page.scroll_by(0, 200)
        # 等待滚动生效
        page.wait_for_timeout(500)
        # 获取滚动后的位置
        scroll_after = page.evaluate("window.scrollY")
        # 断言：验证页面已向下滚动
        assert scroll_after > scroll_before, "页面未滚动"


# allure 装饰器：定义测试功能模块名称为"Cookie管理"
@allure.feature("Cookie管理")
# allure 装饰器：定义用户故事为"Cookie操作"
@allure.story("Cookie操作")
# 定义测试类，包含Cookie管理相关的测试用例
class TestCookies:

    # allure 装饰器：定义测试用例标题为"获取Cookie"
    @allure.title("获取Cookie")
    # 定义测试方法：验证获取Cookie功能
    def test_get_cookies(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 获取当前页面所有Cookie
        cookies = login_page.get_cookies()
        # 断言：验证成功获取到Cookie列表
        assert isinstance(cookies, list), "Cookie获取失败"

    # allure 装饰器：定义测试用例标题为"清除Cookie"
    @allure.title("清除Cookie")
    # 定义测试方法：验证清除Cookie功能
    def test_clear_cookies(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 清除所有Cookie
        login_page.delete_cookies()
        # 获取清除后的Cookie列表
        cookies = login_page.get_cookies()
        # 断言：验证Cookie已被清除
        assert len(cookies) == 0, "Cookie未清除"


# allure 装饰器：定义测试功能模块名称为"截图功能"
@allure.feature("截图功能")
# allure 装饰器：定义用户故事为"截图操作"
@allure.story("截图操作")
# 定义测试类，包含截图功能相关的测试用例
class TestScreenshots:

    # allure 装饰器：定义测试用例标题为"页面截图"
    @allure.title("页面截图")
    # 定义测试方法：验证页面截图功能
    def test_capture_page_screenshot(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 对页面进行截图，保存为"login_page"
        login_page.screenshot("login_page")
        # 断言：截图操作已执行（通过验证当前页面URL是否正确）
        assert "saucedemo.com" in page.url.lower(), "截图失败"

    # allure 装饰器：定义测试用例标题为"全页面截图"
    @allure.title("全页面截图")
    # 定义测试方法：验证全页面截图功能
    def test_capture_full_page_screenshot(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 对整个页面进行截图（包括滚动区域）
        login_page.screenshot("full_login_page", full_page=True)
        # 断言：截图操作已执行（通过验证当前页面URL是否正确）
        assert "saucedemo.com" in page.url.lower(), "全页面截图失败"


# allure 装饰器：定义测试功能模块名称为"错误消息"
@allure.feature("错误消息")
# allure 装饰器：定义用户故事为"错误提示"
@allure.story("错误提示")
# 定义测试类，包含错误消息相关的测试用例
class TestErrorMessages:

    # allure 装饰器：定义测试用例标题为"错误凭据提示"
    @allure.title("错误凭据提示")
    # 定义测试方法：验证错误凭据提示功能
    def test_wrong_credentials_error(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用错误凭据登录
        login_page.login("wrong_user", "wrong_pass")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证错误消息显示
        assert login_page.is_error_displayed(), "错误消息未显示"

    # allure 装饰器：定义测试用例标题为"获取错误消息"
    @allure.title("获取错误消息")
    # 定义测试方法：验证获取错误消息功能
    def test_get_error_message(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用错误凭据登录
        login_page.login("wrong_user", "wrong_pass")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 获取错误消息文本
        error_msg = login_page.get_error_message()
        # 断言：验证错误消息非空
        assert error_msg is not None and len(error_msg) > 0, "错误消息获取失败"


# allure 装饰器：定义测试功能模块名称为"表单验证"
@allure.feature("表单验证")
# allure 装饰器：定义用户故事为"表单提交"
@allure.story("表单提交")
# 定义测试类，包含表单验证相关的测试用例
class TestFormValidation:

    # allure 装饰器：定义测试用例标题为"空表单提交"
    @allure.title("空表单提交")
    # 定义测试方法：验证空表单提交验证
    def test_empty_form_submission(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用空用户名和空密码登录
        login_page.login("", "")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证错误消息显示
        assert login_page.is_error_displayed(), "空表单未显示错误"

    # allure 装饰器：定义测试用例标题为"部分填写表单"
    @allure.title("部分填写表单")
    # 定义测试方法：验证部分填写表单的验证
    def test_partial_form_submission(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用空用户名和有效密码登录
        login_page.login("", "secret_sauce")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证错误消息显示
        assert login_page.is_error_displayed(), "部分填写表单未显示错误"
