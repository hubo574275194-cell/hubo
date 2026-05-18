# 导入 pytest 测试框架
import pytest
# 导入 allure 测试报告库，用于生成漂亮的测试报告
import allure
# 导入登录页面对象，负责登录页面交互
from pages.login_page import LoginPage
# 导入主页页面对象，负责主页交互操作
from pages.home_page import HomePage


# allure 装饰器：定义测试功能模块名称为"导航功能"
@allure.feature("导航功能")
# allure 装饰器：定义用户故事为"菜单操作"
@allure.story("菜单操作")
# 定义测试类，包含所有菜单导航相关的测试用例
class TestNavigation:

    # 使用 pytest fixture，设置为自动使用，在每个测试方法前执行
    @pytest.fixture(autouse=True)
    # 定义初始化方法，完成登录并创建主页对象
    def setup(self, page):
        # 保存页面对象到实例属性
        self.page = page
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 使用有效用户凭据登录
        login_page.login("standard_user", "secret_sauce")
        # 等待页面跳转到 inventory 页面，设置超时时间为10秒
        page.wait_for_url("**/inventory**", timeout=10000)
        # 创建主页页面对象实例
        self.home_page = HomePage(page)

    # allure 装饰器：定义测试用例标题为"打开菜单"
    @allure.title("打开菜单")
    # 定义测试方法：验证打开侧边菜单功能
    def test_open_menu(self):
        # 调用主页方法，打开侧边菜单
        self.home_page.open_menu()
        # 等待登出链接可见，设置超时时间为5秒
        self.home_page.wait_for_selector(self.home_page.logout_link, state="visible", timeout=5000)
        # 断言：验证登出链接可见，确认菜单已打开
        assert self.home_page.is_visible(self.home_page.logout_link), "菜单未打开"

    # allure 装饰器：定义测试用例标题为"关闭菜单"
    @allure.title("关闭菜单")
    # 定义测试方法：验证关闭侧边菜单功能
    def test_close_menu(self):
        # 调用主页方法，打开侧边菜单
        self.home_page.open_menu()
        # 等待关闭按钮可见，设置超时时间为5秒
        self.home_page.wait_for_selector(self.home_page.close_menu, state="visible", timeout=5000)
        # 调用主页方法，关闭侧边菜单
        self.home_page.close_menu_panel()
        # 等待关闭按钮隐藏，设置超时时间为5秒
        self.home_page.wait_for_selector(self.home_page.close_menu, state="hidden", timeout=5000)
        # 断言：验证登出链接不可见，确认菜单已关闭
        assert not self.home_page.is_visible(self.home_page.logout_link), "菜单未关闭"


# allure 装饰器：定义测试功能模块名称为"导航功能"
@allure.feature("导航功能")
# allure 装饰器：定义用户故事为"URL导航"
@allure.story("URL导航")
# 定义测试类，包含所有URL导航相关的测试用例
class TestNavigationUrl:

    # allure 装饰器：定义测试用例标题为"导航到登录页"
    @allure.title("导航到登录页")
    # 定义测试方法：验证导航到登录页面功能
    def test_navigate_to_login(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 等待页面加载完成
        page.wait_for_load_state("load")
        # 断言：验证URL中包含"saucedemo.com"，确认导航到正确页面
        assert "saucedemo.com" in page.url.lower(), "未导航到正确页面"

    # allure 装饰器：定义测试用例标题为"获取当前URL"
    @allure.title("获取当前URL")
    # 定义测试方法：验证获取当前URL功能
    def test_get_current_url(self, page):
        # 创建登录页面对象实例
        login_page = LoginPage(page)
        # 导航到网站首页
        login_page.navigate_to("/")
        # 获取当前页面URL
        url = login_page.get_url()
        # 断言：验证URL中包含"saucedemo.com"，确认URL获取正确
        assert "saucedemo.com" in url.lower(), "URL获取不正确"
