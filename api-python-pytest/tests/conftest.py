import pytest
from clients.auth_client import AuthClient
from utils.config import AUTH_PASSWORD, AUTH_USERNAME


@pytest.fixture(scope="session")
def auth_client():
    client = AuthClient()
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_token(auth_client) -> str:
    """Reusable token fixture for authenticated CRUD requests."""
    response = auth_client.create_token(
        {"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
    )
    assert response.status_code == 200, f"Auth failed: {response.text}"
    token = response.json().get("token")
    assert token, f"Token missing in auth response: {response.text}"
    return token