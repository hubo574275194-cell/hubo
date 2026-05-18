import pytest
import allure
from api.api_client import APIClient


@allure.feature("接口测试")
@allure.story("认证API测试")
class TestAPIAuthentication:

    @pytest.fixture(autouse=True)
    def setup(self, api_client):
        self.api_client = api_client

    @allure.title("测试Bearer令牌认证")
    def test_bearer_auth(self):
        self.api_client.set_auth_token('test-token-123')
        assert self.api_client.token == 'test-token-123'

    @allure.title("测试清除认证令牌")
    def test_clear_auth_token(self):
        self.api_client.set_auth_token('test-token-123')
        self.api_client.clear_auth_token()
        assert self.api_client.token is None

    @allure.title("测试自定义认证类型")
    def test_custom_auth_type(self):
        self.api_client.set_auth_token('api-key-abc', 'ApiKey')
        headers = self.api_client.api.session.headers
        assert headers.get('Authorization') == 'ApiKey api-key-abc'
