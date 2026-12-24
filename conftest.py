import pytest
import requests
import yaml
from pathlib import Path

BASE_URL = "https://jsonplaceholder.typicode.com"
DATA_DIR = Path(__file__).parent / 'data'

class ApiClient:
    def __init__(self, base_url, timeout = 5):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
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
def post_cases():
    with open(DATA_DIR / "posts.yaml" , encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data["post_ids"]

@pytest.fixture(scope="session")
def api_session():
    client  = ApiClient(BASE_URL)
    yield client
    client.close()
