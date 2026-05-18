# 导入 core 模块中的基础页面类
from core.base_page import BasePage


# 定义主页页面类，继承自基础页面类
class HomePage(BasePage):
    """主页页面对象类 - 封装主页的所有元素和操作"""
    
    # 定义页面元素定位器（SauceDemo）
    # 菜单按钮定位器
    menu_button = "#react-burger-menu-btn"
    # 登出链接定位器
    logout_link = "#logout_sidebar_link"
    # 关闭菜单按钮定位器
    close_menu = "#react-burger-cross-btn"
    # 商品列表定位器
    inventory_list = ".inventory_list"
    # 商品项定位器
    inventory_item = ".inventory_item"
    # 购物车链接定位器
    shopping_cart = ".shopping_cart_link"
    # 购物车徽章定位器
    cart_badge = ".shopping_cart_badge"

    # 定义打开菜单方法
    def open_menu(self):
        """打开侧边菜单"""
        # 等待菜单按钮可见，设置超时时间为5秒
        self.wait_for_selector(self.menu_button, state="visible", timeout=5000)
        # 点击菜单按钮
        self.click(self.menu_button)

    # 定义关闭菜单方法
    def close_menu_panel(self):
        """关闭侧边菜单"""
        # 等待关闭按钮可见，设置超时时间为5秒
        self.wait_for_selector(self.close_menu, state="visible", timeout=5000)
        # 点击关闭按钮
        self.click(self.close_menu)

    # 定义登出方法
    def logout(self):
        """执行登出操作"""
        # 打开侧边菜单
        self.open_menu()
        # 等待登出链接可见，设置超时时间为5秒
        self.wait_for_selector(self.logout_link, state="visible", timeout=5000)
        # 点击登出链接
        self.click(self.logout_link)

    # 定义判断是否已登录的方法
    def is_logged_in(self) -> bool:
        """
        判断用户是否已登录
        
        :return: 已登录返回 True，否则返回 False
        """
        # 返回商品列表是否可见（超时时间为5秒）
        return self.is_visible(self.inventory_list, timeout=5000)

    # 定义获取商品数量的方法
    def get_inventory_count(self) -> int:
        """
        获取商品列表中的商品数量
        
        :return: 商品数量
        """
        # 返回商品列表中商品元素的数量
        return self.count(self.inventory_item)

    # 定义添加商品到购物车的方法
    def add_item_to_cart(self, index: int = 0):
        """
        将指定索引的商品添加到购物车
        
        :param index: 商品索引，默认为0（第一个商品）
        """
        # 构建添加按钮的定位器
        add_button = f"{self.inventory_item}:nth-child({index + 1}) button"
        # 等待添加按钮可见，设置超时时间为5秒
        self.wait_for_selector(add_button, state="visible", timeout=5000)
        # 点击添加按钮
        self.click(add_button)

    # 定义进入购物车的方法
    def go_to_cart(self):
        """导航到购物车页面"""
        # 等待购物车链接可见，设置超时时间为5秒
        self.wait_for_selector(self.shopping_cart, state="visible", timeout=5000)
        # 点击购物车链接
        self.click(self.shopping_cart)
