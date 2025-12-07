import requests
from typing import Dict, Any, Optional
import os

# Default to localhost if not specified
BACKEND_URL = os.environ.get("BACKEND_URL", "http://127.0.0.1:8000/api/v1")

class ApiClient:
    def __init__(self):
        self.base_url = BACKEND_URL
        self._access_token = None
        self._refresh_token = None
        self._role = None

    def set_token(self, access_token: str, refresh_token: str):
        self._access_token = access_token
        self._refresh_token = refresh_token

    def get_headers(self) -> Dict[str, str]:
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        if self._access_token:
            headers["Authorization"] = f"Bearer {self._access_token}"
        return headers

    def login(self, username, password) -> bool:
        """Authenticates and stores tokens in memory."""
        try:
            response = requests.post(
                f"{self.base_url}/auth/token",
                data={"username": username, "password": password},
                verify=False # In Dev. In Prod, should point to CA bundle
            )
            if response.status_code == 200:
                data = response.json()
                self.set_token(data["access_token"], data["refresh_token"])
                return True
            return False
        except Exception as e:
            print(f"Login failed: {e}")
            return False

    def post(self, endpoint: str, data: Dict[str, Any]) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return requests.post(url, json=data, headers=self.get_headers(), verify=False)

    def get(self, endpoint: str) -> requests.Response:
        url = f"{self.base_url}{endpoint}"
        return requests.get(url, headers=self.get_headers(), verify=False)

# Singleton to be shared across the app
api_client = ApiClient()
