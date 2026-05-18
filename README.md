# Web 自动化测试框架

基于 Playwright + pytest 的现代化 Web 自动化测试框架，支持 UI 测试和 API 测试。

## 技术栈

- **语言**: Python 3.10+
- **框架**: pytest
- **自动化工具**: Playwright 1.40+
- **报告工具**: Allure
- **配置管理**: PyYAML
- **并行测试**: pytest-xdist

## 项目结构

```
WebTest/
├── api/                 # API 测试模块
│   ├── __init__.py
│   ├── api_client.py    # API 客户端
│   └── base_api.py      # API 基类
├── config/              # 配置文件
│   ├── __init__.py
│   └── config.py        # 配置管理类
├── core/                # 核心模块
│   ├── __init__.py
│   ├── base_page.py     # 页面对象基类
│   ├── browser.py       # 浏览器管理
│   └── logger.py        # 日志管理
├── pages/               # 页面对象
│   ├── __init__.py
│   ├── base_page.py     # 页面基类
│   ├── home_page.py     # 首页
│   ├── login_page.py    # 登录页
│   └── product_page.py  # 产品页
├── tests/               # 测试用例
│   ├── __init__.py
│   ├── conftest.py      # pytest 配置
│   ├── data.py          # 测试数据
│   ├── test_api.py      # API 测试
│   ├── test_api_authentication.py  # API 认证测试
│   ├── test_cart.py     # 购物车测试
│   ├── test_inputs.py   # 输入测试
│   ├── test_login.py    # 登录测试
│   ├── test_navigation.py # 导航测试
│   └── test_order.py    # 订单测试
├── utils/               # 工具类
│   ├── __init__.py
│   ├── screenshot.py    # 截图工具
│   └── yaml_util.py     # YAML 工具
├── conftest.py          # 全局 pytest 配置
├── requirements.txt     # 依赖列表
└── README.md            # 项目说明
```

## 安装步骤

1. **克隆项目**
   ```bash
   git clone <repository-url>
   cd WebTest
   ```

2. **创建虚拟环境**
   ```bash
   python -m venv .venv
   ```

3. **激活虚拟环境**
   ```bash
   # Windows
   .venv\Scripts\activate
   
   # Linux/Mac
   source .venv/bin/activate
   ```

4. **安装依赖**
   ```bash
   pip install -r requirements.txt
   ```

5. **安装浏览器**
   ```bash
   playwright install
   ```

## 运行测试

### 运行所有测试
```bash
pytest
```

### 运行指定测试文件
```bash
pytest tests/test_login.py
```

### 运行指定测试用例
```bash
pytest tests/test_login.py::test_successful_login
```

### 并行运行测试
```bash
pytest -n 4  # 使用 4 个进程
```

### 生成 Allure 报告
```bash
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

### 生成 HTML 报告
```bash
pytest --html=reports/report.html
```

## 配置说明

配置文件位于 `config/config.yaml`（可选），默认配置如下：

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| base_url | https://hmshop-test.itheima.net/ | 测试目标 URL |
| browser | chromium | 浏览器类型 (chromium/firefox/webkit) |
| headless | false | 是否无头模式 |
| timeout | 30000 | 超时时间(毫秒) |
| navigation_timeout | 60000 | 导航超时时间(毫秒) |
| viewport | {"width": 1920, "height": 1080} | 视口大小 |
| screenshot_on_failure | true | 失败时截图 |
| log_level | INFO | 日志级别 |

## 测试数据

测试数据位于 `tests/data.py`，包含测试所需的用户名、密码等数据。

## 编写测试用例

### UI 测试示例

```python
from pages.login_page import LoginPage
from pages.home_page import HomePage

def test_successful_login(page):
    login_page = LoginPage(page)
    home_page = HomePage(page)
    
    login_page.navigate()
    login_page.login("username", "password")
    home_page.verify_page_title()
```

### API 测试示例

```python
from api.api_client import APIClient

def test_api_get_user():
    client = APIClient()
    response = client.get("/api/user/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
```

## 注意事项

1. 确保已安装对应版本的浏览器
2. 测试前确保目标网站可访问
3. 并行测试时注意资源占用
4. 生成报告前确保已安装 allure 命令行工具

## License

MIT License
