import pytest
from clients.auth_client import AuthClient
from clients.booking_client import BookingClient
from utils.config import AUTH_PASSWORD, AUTH_USERNAME
from utils.payloads import build_booking_payload


@pytest.fixture(scope="session")
def auth_client():
    client = AuthClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_token(auth_client: AuthClient) -> str:
    """Reusable token fixture for authenticated CRUD requests."""
    response = auth_client.create_token(
        {"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
    )
    assert response.status_code == 200, f"Auth failed: {response.text}"
    token = response.json().get("token")
    assert token, f"Token missing in auth response: {response.text}"
    return token


@pytest.fixture(scope="session")
def booking_client():
    client = BookingClient()
    yield client
    client.close()


@pytest.fixture
def created_booking(booking_client: BookingClient, auth_token: str):
    """Creates a fresh booking before a test and cleans it up after."""
    payload = build_booking_payload()
    response = booking_client.create_booking(payload)
    assert response.status_code == 200, f"Setup booking failed: {response.text}"

    booking_id = response.json()["bookingid"]
    yield {"id": booking_id, "payload": payload}

    booking_client.delete_booking(booking_id, token=auth_token)

def pytest_html_report_title(report):
    report.title = "Restful Booker API Automation Report"