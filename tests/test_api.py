import pytest
import allure
from api.api_client import APIClient
from api.base_api import BaseAPI


@allure.feature("接口测试")
@allure.story("API基础功能测试")
class TestAPI:

    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client

    @allure.title("测试GET请求")
    def test_get_request(self):
        response = self.api_client.get("/posts/1")
        assert response.status_code == 200
        assert 'userId' in response.json()
        assert 'id' in response.json()
        assert 'title' in response.json()

    @allure.title("测试POST请求")
    def test_post_request(self):
        payload = {
            'title': 'foo',
            'body': 'bar',
            'userId': 1
        }
        response = self.api_client.post("/posts", json=payload)
        assert response.status_code == 201
        assert response.json()['title'] == 'foo'
        assert response.json()['body'] == 'bar'

    @allure.title("测试PUT请求")
    def test_put_request(self):
        payload = {
            'id': 1,
            'title': 'updated title',
            'body': 'updated body',
            'userId': 1
        }
        response = self.api_client.put("/posts/1", json=payload)
        assert response.status_code == 200
        assert response.json()['title'] == 'updated title'

    @allure.title("测试DELETE请求")
    def test_delete_request(self):
        response = self.api_client.delete("/posts/1")
        assert response.status_code == 200

    @allure.title("测试请求头设置")
    def test_custom_headers(self):
        api = BaseAPI("https://jsonplaceholder.typicode.com")
        api.set_header('X-Custom-Header', 'test-value')
        response = api.get("/posts/1")
        assert response.status_code == 200

    @allure.title("测试参数化GET请求")
    @pytest.mark.parametrize("post_id,expected_status", [(1, 200), (100, 200), (999, 404)])
    def test_parametrized_get(self, post_id, expected_status):
        response = self.api_client.get(f"/posts/{post_id}")
        assert response.status_code == expected_status


@allure.feature("接口测试")
@allure.story("用户相关API")
class TestUserAPI:

    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client

    @allure.title("获取用户列表")
    def test_get_users(self):
        response = self.api_client.get("/users")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0

    @allure.title("获取单个用户")
    def test_get_single_user(self):
        response = self.api_client.get("/users/1")
        assert response.status_code == 200
        user = response.json()
        assert 'name' in user
        assert 'email' in user
        assert 'address' in user


@allure.feature("接口测试")
@allure.story("错误处理测试")
class TestAPIErrorHandling:

    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client

    @allure.title("测试404错误")
    def test_404_error(self):
        response = self.api_client.get("/nonexistent")
        assert response.status_code == 404

    @allure.title("测试请求超时")
    def test_request_timeout(self):
        api = BaseAPI("https://httpbin.org")
        try:
            response = api.get("/delay/10", timeout=1)
        except Exception as e:
            assert 'timeout' in str(e).lower()
