from typing import Optional
from api.base_api import BaseAPI
from config.config import Config


class APIClient:
    _instance = None

    def __new__(cls, api_base_url: Optional[str] = None):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize(api_base_url)
        return cls._instance

    def _initialize(self, api_base_url: Optional[str]):
        config = Config.get_instance()
        self.base_url = api_base_url or config.get('api_base_url', '')
        if not self.base_url:
            self.base_url = config.get('base_url', '').replace('https://', 'https://api.')
        self.api = BaseAPI(self.base_url)
        self.token = None

    @classmethod
    def get_instance(cls, api_base_url: Optional[str] = None) -> 'APIClient':
        if cls._instance is None:
            cls(api_base_url)
        return cls._instance

    def set_auth_token(self, token: str, token_type: str = 'Bearer') -> None:
        self.token = token
        self.api.set_header('Authorization', f'{token_type} {token}')

    def clear_auth_token(self) -> None:
        self.token = None
        self.api.session.headers.pop('Authorization', None)

    def request(self, method: str, endpoint: str, **kwargs):
        return self.api._request(method, endpoint, **kwargs)

    def get(self, endpoint: str, **kwargs):
        return self.api.get(endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs):
        return self.api.post(endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs):
        return self.api.put(endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs):
        return self.api.delete(endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs):
        return self.api.patch(endpoint, **kwargs)

    def close(self):
        self.api.close()
        APIClient._instance = None
