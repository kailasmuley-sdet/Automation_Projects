import allure
import requests

BASE_URL = "https://restful-booker.herokuapp.com"

@allure.epic("Restful Booker API")
@allure.feature("Health Check")
@allure.story("Ping Endpoint")
@allure.severity(allure.severity_level.BLOCKER)
def test_restful_booker_ping():
    response = requests.get(f"{BASE_URL}/ping", timeout=10)
    assert response.status_code == 201