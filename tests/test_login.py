# 导入 pytest 测试框架
import pytest
# 导入 allure 测试报告库，用于生成漂亮的测试报告
import allure
# 导入登录页面对象，负责页面交互操作
from pages.login_page import LoginPage
# 导入 YAML 工具类，用于加载外部测试数据
from utils.yaml_util import load_login_data


# allure 装饰器：定义测试功能模块名称为"登录功能"
@allure.feature("登录功能")
# allure 装饰器：定义用户故事为"用户登录"
@allure.story("用户登录")
# 定义测试类，包含所有登录相关的测试用例
class TestLogin:

    # allure 装饰器：定义测试用例标题为"有效用户登录成功"
    @allure.title("有效用户登录成功")
    # 定义测试方法：验证有效用户能够成功登录
    def test_login_success(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 调用登录方法，使用有效用户名和密码进行登录
        login_page.login("standard_user", "secret_sauce")
        # 等待页面跳转到 inventory 页面，设置超时时间为10秒
        page.wait_for_url("**/inventory**", timeout=10000)
        # 断言：验证登录后URL中包含"inventory"，确认登录成功跳转
        assert "inventory" in page.url.lower(), "登录后未跳转到商品列表页"

    # allure 装饰器：定义测试用例标题为"无效用户登录失败"
    @allure.title("无效用户登录失败")
    # 使用 pytest 参数化装饰器，定义多组无效用户名和密码组合
    @pytest.mark.parametrize("username,password", [
        # 第一组：错误用户名和错误密码
        ("wrong_user", "wrong_pass"),
        # 第二组：空用户名和空密码
        ("", ""),
        # 第三组：正确用户名但错误密码
        ("standard_user", "wrong_password"),
    ])
     # 定义测试方法：验证无效用户无法登录
    def test_login_failure(self, page, username, password):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 调用登录方法，使用参数化的无效用户名和密码
        login_page.login(username, password)
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证错误信息是否显示在页面上
        assert login_page.is_error_displayed(), "预期显示错误但未显示"

    # allure 装饰器：定义测试用例标题为"数据驱动登录测试"
    @allure.title("数据驱动登录测试")
    # 使用 pytest 参数化装饰器，从 YAML 文件加载测试数据
    @pytest.mark.parametrize("user_data", load_login_data())
    # 定义测试方法：使用外部数据验证登录功能
    def test_login_data_driven(self, page, user_data):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 调用登录方法，从测试数据中获取用户名和密码
        login_page.login(user_data.get("username"), user_data.get("password"))
        # 等待页面加载完成
        page.wait_for_load_state("load")

    # allure 装饰器：定义测试用例标题为"锁定用户登录失败"
    @allure.title("锁定用户登录失败")
    # 定义测试方法：验证被锁定的用户无法登录
    def test_locked_user_login(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 调用登录方法，使用被锁定的用户名和密码
        login_page.login("locked_out_user", "secret_sauce")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证错误信息是否显示，锁定用户应该显示错误提示
        assert login_page.is_error_displayed(), "锁定用户应显示错误"

    # allure 装饰器：定义测试用例标题为"空用户名登录"
    @allure.title("空用户名登录")
    # 定义测试方法：验证空用户名无法登录
    def test_empty_username_login(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 调用登录方法，使用空用户名和有效密码
        login_page.login("", "secret_sauce")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证错误信息是否显示，空用户名应该显示错误提示
        assert login_page.is_error_displayed(), "空用户名应显示错误"

    # allure 装饰器：定义测试用例标题为"空密码登录"
    @allure.title("空密码登录")
    def test_empty_password_login(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 调用登录方法，使用有效用户名和空密码
        login_page.login("standard_user", "")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证错误信息是否显示，空密码应该显示错误提示
        assert login_page.is_error_displayed(), "空密码应显示错误"

    # allure 装饰器：定义测试用例标题为"登录后登出"
    @allure.title("登录后登出")
    # 定义测试方法：验证用户登录后能够成功登出
    def test_logout_after_login(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 调用登录方法，使用有效用户名和密码进行登录
        login_page.login("standard_user", "secret_sauce")
        # 等待页面跳转到 inventory 页面
        page.wait_for_url("**/inventory**")
        # 导入 HomePage 用于执行登出操作
        from pages.home_page import HomePage
        # 创建首页对象实例
        home_page = HomePage(page)
        # 调用登出方法
        home_page.logout()
        # 断言：验证登出后返回到登录页面
        assert "saucedemo.com" in page.url.lower(), "登出后应返回到登录页面"
    

