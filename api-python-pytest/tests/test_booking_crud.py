import allure
from utils.payloads import build_booking_payload
from utils.schema_validator import assert_valid_schema

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Create Booking")
@allure.severity(allure.severity_level.BLOCKER)
def test_create_booking(booking_client, auth_token):
    payload = build_booking_payload(firstname="Sam", lastname="Carter", totalprice=310)
    response = booking_client.create_booking(payload)

    assert response.status_code == 200
    body = response.json()
    assert_valid_schema(body, "create_booking_schema.json")
    assert isinstance(body["bookingid"], int) and body["bookingid"] > 0
    assert body["booking"] == payload

    # Clean up created record
    booking_client.delete_booking(body["bookingid"], token=auth_token)

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Get Booking by ID")
@allure.severity(allure.severity_level.BLOCKER)
def test_get_booking_by_id(booking_client, created_booking):
    response = booking_client.get_booking(created_booking["id"])

    assert response.status_code == 200
    assert response.json() == created_booking["payload"]
    assert_valid_schema(response.json(), "booking_schema.json")


@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Filter Booking IDs by Name")
@allure.severity(allure.severity_level.NORMAL)
def test_get_booking_ids_filter_by_name(booking_client, created_booking):
    payload = created_booking["payload"]
    response = booking_client.get_booking_ids(
        params={
            "firstname": payload["firstname"],
            "lastname": payload["lastname"],
        }
    )

    assert response.status_code == 200
    booking_ids = [item["bookingid"] for item in response.json()]
    assert created_booking["id"] in booking_ids

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Update Booking")
@allure.severity(allure.severity_level.BLOCKER)
def test_update_booking_put(booking_client, created_booking, auth_token):
    updated_payload = build_booking_payload(
        firstname="Jordan",
        lastname="Lee",
        totalprice=499,
        depositpaid=False,
        checkin="2026-10-10",
        checkout="2026-10-15",
        additionalneeds="Late Checkout",
    )

    response = booking_client.update_booking(
        created_booking["id"], updated_payload, token=auth_token
    )
    assert response.status_code == 200
    assert response.json() == updated_payload

    # Verify persistence with a follow-up GET
    verify_response = booking_client.get_booking(created_booking["id"])
    assert verify_response.status_code == 200
    assert verify_response.json() == updated_payload
    assert_valid_schema(response.json(), "booking_schema.json")

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Partial Update Booking")
@allure.severity(allure.severity_level.NORMAL)
def test_partial_update_booking_patch(booking_client, created_booking, auth_token):
    patch_payload = {"firstname": "Maya", "totalprice": 375}

    response = booking_client.partial_update_booking(
        created_booking["id"], patch_payload, token=auth_token
    )
    assert response.status_code == 200
    body = response.json()
    assert_valid_schema(body, "booking_schema.json")

    # Updated fields changed
    assert body["firstname"] == "Maya"
    assert body["totalprice"] == 375
    # Untouched fields remained intact
    assert body["lastname"] == created_booking["payload"]["lastname"]
    assert body["bookingdates"] == created_booking["payload"]["bookingdates"]
    assert body["additionalneeds"] == created_booking["payload"]["additionalneeds"]

@allure.epic("Restful Booker API")
@allure.feature("Booking Management")
@allure.story("Delete Booking")
@allure.severity(allure.severity_level.BLOCKER)
def test_delete_booking(booking_client, auth_token):
    payload = build_booking_payload(firstname="Delete", lastname="Target")
    create_response = booking_client.create_booking(payload)
    assert create_response.status_code == 200
    booking_id = create_response.json()["bookingid"]

    # Restful Booker returns 201 Created on successful deletion
    delete_response = booking_client.delete_booking(booking_id, token=auth_token)
    assert delete_response.status_code == 201

    # Confirm record no longer exists
    get_response = booking_client.get_booking(booking_id)
    assert get_response.status_code == 404    