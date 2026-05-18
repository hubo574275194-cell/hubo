import json
import requests
from requests import Response
from typing import Dict, Any, Optional, Union
from core.logger import log


class BaseAPI:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })

    def _request(self, method: str, endpoint: str, **kwargs) -> Response:
        url = f"{self.base_url}{endpoint}"
        log.info(f"API Request: {method.upper()} {url}")
        if 'json' in kwargs:
            log.debug(f"Request Body: {json.dumps(kwargs['json'], indent=2)}")
        
        response = self.session.request(method, url, **kwargs)
        
        log.info(f"API Response: {response.status_code}")
        if response.text:
            try:
                log.debug(f"Response Body: {json.dumps(response.json(), indent=2)}")
            except:
                log.debug(f"Response Body: {response.text}")
        
        return response

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        return self._request('GET', endpoint, params=params, **kwargs)

    def post(self, endpoint: str, data: Optional[Dict[str, Any]] = None, json: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        return self._request('POST', endpoint, data=data, json=json, **kwargs)

    def put(self, endpoint: str, data: Optional[Dict[str, Any]] = None, json: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        return self._request('PUT', endpoint, data=data, json=json, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> Response:
        return self._request('DELETE', endpoint, **kwargs)

    def patch(self, endpoint: str, data: Optional[Dict[str, Any]] = None, json: Optional[Dict[str, Any]] = None, **kwargs) -> Response:
        return self._request('PATCH', endpoint, data=data, json=json, **kwargs)

    def set_header(self, key: str, value: str) -> None:
        self.session.headers[key] = value

    def get_header(self, key: str) -> Optional[str]:
        return self.session.headers.get(key)

    def clear_headers(self) -> None:
        self.session.headers.clear()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })

    def close(self) -> None:
        self.session.close()

    def __del__(self):
        self.close()
