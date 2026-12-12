import requests
from utils.config import BASE_URL, DEFAULT_TIMEOUT


class BookingClient:
    """Service client for Restful Booker /booking CRUD endpoints."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(
            {
                "Content-Type": "application/json",
                "Accept": "application/json",
            }
        )

    def _auth_headers(self, token: str | None) -> dict:
        return {"Cookie": f"token={token}"} if token else {}

    def get_booking_ids(self, params: dict | None = None) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/booking",
            params=params,
            timeout=DEFAULT_TIMEOUT,
        )

    def get_booking(self, booking_id: int | str) -> requests.Response:
        return self.session.get(
            f"{self.base_url}/booking/{booking_id}",
            timeout=DEFAULT_TIMEOUT,
        )

    def create_booking_raw(self, raw_body: str) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/booking",
            data=raw_body,
            timeout=DEFAULT_TIMEOUT,
        )

    def create_booking(self, payload: dict) -> requests.Response:
        return self.session.post(
            f"{self.base_url}/booking",
            json=payload,
            timeout=DEFAULT_TIMEOUT,
        )

    def update_booking(
        self, booking_id: int, payload: dict, token: str | None = None
    ) -> requests.Response:
        return self.session.put(
            f"{self.base_url}/booking/{booking_id}",
            json=payload,
            headers=self._auth_headers(token),
            timeout=DEFAULT_TIMEOUT,
        )

    def partial_update_booking(
        self, booking_id: int, payload: dict, token: str | None = None
    ) -> requests.Response:
        return self.session.patch(
            f"{self.base_url}/booking/{booking_id}",
            json=payload,
            headers=self._auth_headers(token),
            timeout=DEFAULT_TIMEOUT,
        )

    def delete_booking(
        self, booking_id: int, token: str | None = None
    ) -> requests.Response:
        return self.session.delete(
            f"{self.base_url}/booking/{booking_id}",
            headers=self._auth_headers(token),
            timeout=DEFAULT_TIMEOUT,
        )

    def close(self) -> None:
        self.session.close()