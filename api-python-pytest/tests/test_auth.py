import allure
import pytest
from utils.config import AUTH_PASSWORD, AUTH_USERNAME
from utils.schema_validator import assert_valid_schema

@allure.epic("Restful Booker API")
@allure.feature("Authentication")
@allure.story("Valid Token Generation")
@allure.severity(allure.severity_level.BLOCKER)
def test_create_token_success(auth_client):
    payload = {"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
    response = auth_client.create_token(payload)

    assert response.status_code == 200
    body = response.json()
    assert "token" in body
    assert isinstance(body["token"], str)
    assert len(body["token"]) > 0
    assert_valid_schema(body, "auth_token_schema.json")

@allure.epic("Restful Booker API")
@allure.feature("Authentication")
@allure.story("Invalid Credentials Handling")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.parametrize(
    "payload",
    [
        pytest.param(
            {"username": AUTH_USERNAME, "password": "wrongpassword"},
            id="invalid_password",
        ),
        pytest.param(
            {"username": "invalid_user", "password": AUTH_PASSWORD},
            id="invalid_username",
        ),
        pytest.param(
            {"username": "", "password": ""},
            id="empty_credentials",
        ),
        pytest.param(
            {"username": AUTH_USERNAME},
            id="missing_password",
        ),
        pytest.param(
            {},
            id="empty_payload",
        ),
    ],
)
def test_create_token_failure(auth_client, payload):
    response = auth_client.create_token(payload)

    # Restful Booker returns HTTP 200 with {"reason": "Bad credentials"} on failure
    assert response.status_code == 200
    body = response.json()
    assert "token" not in body
    assert body.get("reason") == "Bad credentials"