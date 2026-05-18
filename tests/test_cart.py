# 导入 pytest 测试框架
import pytest
# 导入 allure 测试报告库，用于生成漂亮的测试报告
import allure
# 导入登录页面对象，负责登录页面交互
from pages.login_page import LoginPage
# 导入主页页面对象，负责主页交互操作
from pages.home_page import HomePage


# allure 装饰器：定义测试功能模块名称为"购物车功能"
@allure.feature("购物车功能")
# allure 装饰器：定义用户故事为"购物车操作"
@allure.story("购物车操作")
# 定义测试类，包含所有购物车相关的测试用例
class TestCart:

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

    # allure 装饰器：定义测试用例标题为"添加商品到购物车"
    @allure.title("添加商品到购物车")
    # 定义测试方法：验证添加商品到购物车功能
    def test_add_to_cart(self):
        # 获取添加商品前购物车中的商品数量
        initial_count = self.home_page.count(".shopping_cart_badge")
        # 调用主页方法，添加第一个商品到购物车
        self.home_page.add_item_to_cart(0)
        # 等待页面加载完成
        self.page.wait_for_load_state("load")
        # 获取添加商品后购物车中的商品数量
        new_count = self.home_page.count(".shopping_cart_badge")
        # 断言：验证购物车数量增加了1
        assert new_count == initial_count + 1, "购物车数量未增加"

    # allure 装饰器：定义测试用例标题为"进入购物车"
    @allure.title("进入购物车")
    # 定义测试方法：验证进入购物车页面功能
    def test_go_to_cart(self):
        # 调用主页方法，添加第一个商品到购物车
        self.home_page.add_item_to_cart(0)
        # 等待页面加载完成
        self.page.wait_for_load_state("load")
        # 调用主页方法，导航到购物车页面
        self.home_page.go_to_cart()
        # 等待页面跳转到购物车页面，设置超时时间为5秒
        self.page.wait_for_url("**/cart**", timeout=5000)
        # 断言：验证URL中包含"cart"，确认成功进入购物车页面
        assert "cart" in self.page.url.lower(), "未进入购物车页面"
