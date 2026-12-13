import allure
import pytest
from utils.payloads import build_booking_payload


@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Negative & Edge Test Cases")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "booking_id",
    [
        pytest.param(99999999, id="nonexistent_numeric_id"),
        pytest.param("invalid-id", id="non_numeric_id"),
    ],
)
def test_get_nonexistent_booking_returns_404(booking_client, booking_id):
    response = booking_client.get_booking(booking_id)
    assert response.status_code == 404


@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Negative & Edge Test Cases")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "token",
    [
        pytest.param(None, id="missing_token"),
        pytest.param("invalid_token_123", id="invalid_token"),
    ],
)
def test_delete_booking_without_valid_auth_returns_403(
    booking_client, created_booking, token
):
    response = booking_client.delete_booking(created_booking["id"], token=token)
    assert response.status_code == 403


@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Negative & Edge Test Cases")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize("method", ["put", "patch"])
def test_update_booking_without_auth_returns_403(
    booking_client, created_booking, method
):
    if method == "put":
        response = booking_client.update_booking(
            created_booking["id"], build_booking_payload(), token=None
        )
    else:
        response = booking_client.partial_update_booking(
            created_booking["id"], {"firstname": "Unauthorized"}, token=None
        )
    assert response.status_code == 403

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Negative & Edge Test Cases")
@allure.severity(allure.severity_level.NORMAL)
def test_delete_nonexistent_booking_returns_405(booking_client, auth_token):
    # Restful Booker returns 405 Method Not Allowed when deleting an unknown ID
    response = booking_client.delete_booking(99999999, token=auth_token)
    assert response.status_code == 405

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Negative & Edge Test Cases")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.parametrize(
    "invalid_payload",
    [
        pytest.param(
            {k: v for k, v in build_booking_payload().items() if k != "firstname"},
            id="missing_firstname",
        ),
        pytest.param(
            {k: v for k, v in build_booking_payload().items() if k != "lastname"},
            id="missing_lastname",
        ),
        pytest.param(
            {k: v for k, v in build_booking_payload().items() if k != "bookingdates"},
            id="missing_bookingdates",
        ),
        pytest.param({}, id="empty_payload"),
    ],
)
def test_create_booking_missing_required_fields_fails(
    booking_client, invalid_payload
):
    # Restful Booker returns 500 Internal Server Error when required fields are omitted
    response = booking_client.create_booking(invalid_payload)
    assert response.status_code == 500

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Negative & Edge Test Cases")
@allure.severity(allure.severity_level.NORMAL)
def test_create_booking_malformed_json_returns_400(booking_client):
    response = booking_client.create_booking_raw('{"firstname": "Broken"')
    assert response.status_code == 400


@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Negative & Edge Test Cases")
@allure.severity(allure.severity_level.NORMAL)
def test_create_booking_without_optional_additionalneeds(
    booking_client, auth_token
):
    payload = build_booking_payload()
    del payload["additionalneeds"]

    response = booking_client.create_booking(payload)
    assert response.status_code == 200
    body = response.json()
    assert body["booking"]["firstname"] == payload["firstname"]
    assert "additionalneeds" not in body["booking"]

    booking_client.delete_booking(body["bookingid"], token=auth_token)