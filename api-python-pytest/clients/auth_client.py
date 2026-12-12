import requests
from utils.config import BASE_URL, DEFAULT_TIMEOUT


class AuthClient:
    """Service client for Restful Booker authentication endpoints."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

    def create_token(self, payload: dict) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/auth",
            json=payload,
            timeout=DEFAULT_TIMEOUT,
        )

    def close(self) -> None:
        self.session.close()