import requests

BASE_URL = "https://restful-booker.herokuapp.com"


def test_restful_booker_ping():
    response = requests.get(f"{BASE_URL}/ping", timeout=10)
    assert response.status_code == 201