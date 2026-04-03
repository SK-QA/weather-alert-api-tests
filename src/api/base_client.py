import requests
from src.utils.config import BASE_URL, HEADERS, REQUEST_TIMEOUT


class BaseClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update(HEADERS)
        self.timeout = REQUEST_TIMEOUT

    def get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        return self.session.get(url, params=params, timeout=self.timeout)

    def get_by_url(self, url, params=None):
        return self.session.get(url, params=params, timeout=self.timeout)

    def get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        try:
            return self.session.get(url, params=params, timeout=self.timeout)
        except requests.exceptions.RequestException as e:
            raise AssertionError(f"Request failed: {e}")
