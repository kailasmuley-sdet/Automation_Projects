def build_booking_payload(
    firstname: str = "Alex",
    lastname: str = "Rivera",
    totalprice: int = 250,
    depositpaid: bool = True,
    checkin: str = "2026-09-01",
    checkout: str = "2026-09-05",
    additionalneeds: str = "Breakfast",
) -> dict:
    return {
        "firstname": firstname,
        "lastname": lastname,
        "totalprice": totalprice,
        "depositpaid": depositpaid,
        "bookingdates": {
            "checkin": checkin,
            "checkout": checkout,
        },
        "additionalneeds": additionalneeds,
    }