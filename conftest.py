# 导入 pytest 测试框架
import pytest
# 导入 os 模块，用于文件路径操作
import os
# 导入 allure 测试报告库
import allure
# 导入登录页面对象
from pages.login_page import LoginPage


# pytest fixture：获取浏览器配置
@pytest.fixture(scope="session")
def browser_config():
    """
    获取浏览器配置
    
    :return: 浏览器配置字典
    """
    from config.config import config
    return {
        "browser": config.get("browser", "chromium"),
        "headless": config.get("headless", False),
        "viewport": config.get("viewport", {"width": 1920, "height": 1080})
    }


# pytest fixture：获取基础 URL
@pytest.fixture(scope="session")
def base_url():
    """
    获取测试网站的基础 URL
    
    :return: 基础 URL
    """
    from config.config import config
    return config.get("base_url", "https://www.saucedemo.com")


# pytest fixture：YAML 数据缓存
@pytest.fixture(scope="session")
def yaml_cache():
    """
    YAML 数据缓存，用于在测试会话中共享加载的数据
    
    :return: 缓存字典
    """
    return {}


# pytest fixture：浏览器页面（自动管理生命周期）
@pytest.fixture(scope="function")
def page(playwright):
    """
    创建浏览器页面 fixture，自动管理页面的启动和关闭
    
    :param playwright: pytest-playwright 提供的 Playwright 实例
    :return: Playwright Page 对象
    """
    # 从配置获取浏览器类型和无头模式设置
    from config.config import config
    browser_type = config.get("browser", "chromium")
    headless = config.get("headless", False)
    
    # 启动指定类型的浏览器
    browser = getattr(playwright, browser_type).launch(headless=headless)
    
    # 创建浏览器上下文
    context = browser.new_context(
        viewport=config.get("viewport", {"width": 1920, "height": 1080})
    )
    
    # 创建新页面
    page = context.new_page()
    
    # 设置页面导航超时时间
    page.set_default_navigation_timeout(config.get("navigation_timeout", 60000))
    
    # 将页面传递给测试用例
    yield page
    
    # 测试完成后关闭页面和浏览器
    page.close()
    context.close()
    browser.close()


# pytest fixture：启用追踪的页面
@pytest.fixture(scope="function")
def page_with_trace(playwright):
    """
    创建启用追踪功能的浏览器页面，用于调试
    
    :param playwright: pytest-playwright 提供的 Playwright 实例
    :return: Playwright Page 对象
    """
    from config.config import config
    browser_type = config.get("browser", "chromium")
    headless = config.get("headless", False)
    
    # 启动浏览器
    browser = getattr(playwright, browser_type).launch(headless=headless)
    
    # 创建带有追踪功能的浏览器上下文
    context = browser.new_context(
        viewport=config.get("viewport", {"width": 1920, "height": 1080})
    )
    
    # 开始追踪
    context.tracing.start(snapshots=True, screenshots=True)
    
    # 创建新页面
    page = context.new_page()
    page.set_default_navigation_timeout(config.get("navigation_timeout", 60000))
    
    # 将页面传递给测试用例
    yield page
    
    # 停止追踪并保存追踪文件
    context.tracing.stop(path="trace.zip")
    
    # 关闭页面和浏览器
    page.close()
    context.close()
    browser.close()


# pytest fixture：已登录的页面
@pytest.fixture(scope="function")
def logged_in_page(page):
    """
    创建已登录状态的页面 fixture
    
    :param page: Playwright Page 对象
    :return: 已登录的 Playwright Page 对象
    """
    # 创建登录页面对象
    login_page = LoginPage(page)
    
    # 导航到首页
    login_page.navigate_to("/")
    
    # 使用有效凭据登录
    login_page.login("standard_user", "secret_sauce")
    
    # 等待页面加载完成
    page.wait_for_load_state("load")
    
    # 返回已登录的页面
    yield page


# pytest fixture：API 客户端（预留）
@pytest.fixture(scope="function")
def api_client():
    """
    API 客户端 fixture（预留，用于 API 测试）
    
    :return: API 客户端实例
    """
    # 这里可以添加 API 客户端的初始化逻辑
    # 例如：创建一个 HTTP 客户端或 GraphQL 客户端
    class MockAPIClient:
        def get(self, endpoint):
            pass
        
        def post(self, endpoint, data):
            pass
    
    yield MockAPIClient()


# pytest fixture：页面加载等待
@pytest.fixture(scope="function")
def wait_for_page_load(page):
    """
    页面加载等待 fixture，提供等待页面加载的方法
    
    :param page: Playwright Page 对象
    :return: 等待函数
    """
    def wait(state="load", timeout=30000):
        """
        等待页面加载完成
        
        :param state: 加载状态，可选值：load、domcontentloaded、networkidle
        :param timeout: 超时时间（毫秒）
        """
        page.wait_for_load_state(state, timeout=timeout)
    
    return wait


# pytest fixture：标签页切换
@pytest.fixture(scope="function")
def switch_page(page):
    """
    标签页切换 fixture，提供页面切换功能
    
    :param page: Playwright Page 对象
    :return: 切换函数
    """
    def switch(index=0):
        """
        切换到指定索引的标签页
        
        :param index: 标签页索引，默认为0（第一个标签页）
        """
        # 获取当前上下文的所有页面
        pages = page.context.pages
        
        # 如果索引有效，切换到指定页面
        if 0 <= index < len(pages):
            pages[index].bring_to_front()
            return pages[index]
        else:
            raise IndexError("标签页索引超出范围")
    
    return switch


# pytest hook：测试配置
def pytest_configure(config):
    """
    pytest 配置 hook，在测试开始前执行配置操作
    
    :param config: pytest 配置对象
    """
    # 确保报告目录存在
    report_dirs = ["reports", "reports/screenshots", "logs"]
    for dir_path in report_dirs:
        if not os.path.exists(dir_path):
            os.makedirs(dir_path)


# pytest hook：测试开始前
def pytest_runtest_setup(item):
    """
    pytest 测试开始前 hook，在每个测试用例执行前执行
    
    :param item: 测试用例对象
    """
    # 记录测试用例开始执行的日志
    from core.logger import logger
    logger.info(f"开始执行测试用例: {item.name}")


# pytest hook：测试结束后
def pytest_runtest_teardown(item):
    """
    pytest 测试结束后 hook，在每个测试用例执行后执行
    
    :param item: 测试用例对象
    """
    # 记录测试用例执行完成的日志
    from core.logger import logger
    logger.info(f"测试用例执行完成: {item.name}")


# pytest hook：测试报告生成
def pytest_runtest_makereport(item, call):
    """
    pytest 测试报告生成 hook，用于在测试失败时捕获截图
    
    :param item: 测试用例对象
    :param call: 测试调用对象
    """
    # 如果测试失败
    if call.excinfo is not None:
        # 获取页面对象
        page = item.funcargs.get("page", None)
        
        if page:
            # 生成截图文件名
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"fail_{item.name}_{timestamp}"
            
            # 确保截图目录存在
            screenshot_dir = "reports/screenshots"
            if not os.path.exists(screenshot_dir):
                os.makedirs(screenshot_dir)
            
            # 捕获失败截图
            page.screenshot(path=os.path.join(screenshot_dir, f"{screenshot_name}.png"))
            
            # 添加截图到 allure 报告
            allure.attach(
                page.screenshot(),
                name=screenshot_name,
                attachment_type=allure.attachment_type.PNG
            )


# pytest hook：测试收集后修改
def pytest_collection_modifyitems(items):
    """
    pytest 测试收集后修改 hook，用于为测试用例添加依赖标记
    
    :param items: 测试用例列表
    """
    # 这里可以添加测试用例的依赖处理逻辑
    # 例如：根据标记跳过某些测试或调整执行顺序
    pass
