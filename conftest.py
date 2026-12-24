import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

class ApiClient:
    def __init__(self, base_url, timeout = 5):
        self.base_url = base_url.rstrip('/')
        self.timout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})
    
    def get(self, path, **kwargs):
        kwargs.setdefault('timeout', self.timeout)
        return self.session.get(f"{self.base_url}{path}", **kwargs)
    
    def post(self, path, **kwargs):
        kwargs.setdefault('timeout', self.timeout)
        return self.session.post(f"{self.base_url}{path}", **kwargs)
    
    def close(self):
        self.session.close()


@pytest.fixture(scope="session")
def api_session():
    client  = ApiClient()
    yield client
    client.close()
