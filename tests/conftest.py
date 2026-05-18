import pytest
from api.api_client import APIClient


@pytest.fixture(scope="module")
def api_client():
    """创建API客户端fixture，供所有接口测试使用"""
    client = APIClient()
    yield client
    client.close()


@pytest.fixture(scope="function")
def api_with_auth():
    """创建带有认证的API客户端fixture"""
    client = APIClient()
    client.set_auth_token('test-token-123')
    yield client
    client.close()
