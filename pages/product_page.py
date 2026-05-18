# 导入 core 模块中的基础页面类
from core.base_page import BasePage


# 定义产品页面类，继承自基础页面类
class ProductPage(BasePage):
    """产品页面类 - 封装产品页面的所有元素和操作（适配黑马商城测试环境）"""
    
    # 定义页面元素定位器
    inventory_item = ".goods-item"
    add_cart_btn = ".add-cart-btn"
    remove_btn = ".remove-cart-btn"
    item_name = ".goods-name"
    item_price = ".goods-price"
    cart_link = ".cart-link"
    cart_badge = ".cart-badge"

    # 定义添加单个商品的方法
    def add_product(self, index: int = 0):
        """
        添加单个商品到购物车
        
        :param index: 商品索引，默认为0（第一个商品）
        """
        # 构建添加按钮的定位器
        add_button = f"{self.inventory_item}:nth-child({index + 1}) {self.add_cart_btn}"
        # 等待添加按钮可见，设置超时时间为5秒
        self.wait_for_selector(add_button, state="visible", timeout=5000)
        # 点击添加按钮
        self.click(add_button)

    # 定义移除单个商品的方法
    def remove_product(self, index: int = 0):
        """
        从购物车中移除单个商品
        
        :param index: 商品索引，默认为0（第一个商品）
        """
        # 构建移除按钮的定位器
        remove_button = f"{self.inventory_item}:nth-child({index + 1}) {self.remove_btn}"
        # 等待移除按钮可见，设置超时时间为5秒
        self.wait_for_selector(remove_button, state="visible", timeout=5000)
        # 点击移除按钮
        self.click(remove_button)

    # 定义添加所有商品的方法
    def add_all_products(self):
        """将所有商品添加到购物车"""
        # 获取商品数量
        count = self.get_product_count()
        # 遍历所有商品，依次添加到购物车
        for i in range(count):
            self.add_product(i)

    # 定义获取商品数量的方法
    def get_product_count(self) -> int:
        """
        获取商品列表中的商品数量
        
        :return: 商品数量
        """
        # 返回商品列表中商品元素的数量
        return self.count(self.inventory_item)

    # 定义获取所有商品名称的方法
    def get_product_names(self) -> list:
        """
        获取所有商品的名称
        
        :return: 商品名称列表
        """
        # 获取所有商品名称元素的文本内容
        return [item.text for item in self.page.locator(self.item_name).all()]

    # 定义获取所有商品价格的方法
    def get_product_prices(self) -> list:
        """
        获取所有商品的价格
        
        :return: 商品价格列表
        """
        # 获取所有商品价格元素的文本内容
        return [item.text for item in self.page.locator(self.item_price).all()]

    # 定义进入购物车的方法
    def go_to_cart(self):
        """导航到购物车页面"""
        # 等待购物车链接可见，设置超时时间为5秒
        self.wait_for_selector(self.cart_link, state="visible", timeout=5000)
        # 点击购物车链接
        self.click(self.cart_link)

    # 定义获取购物车中商品数量的方法
    def get_cart_count(self) -> int:
        """
        获取购物车中商品的数量
        
        :return: 购物车中商品数量
        """
        # 获取购物车徽章元素
        badge = self.page.locator(self.cart_badge)
        # 如果徽章可见，返回其文本内容转换为整数
        if badge.is_visible():
            return int(badge.text_content())
        # 否则返回0
        return 0
