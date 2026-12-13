import os
import platform
import shutil
import subprocess
from pathlib import Path

import pytest
from clients.auth_client import AuthClient
from clients.booking_client import BookingClient
from utils.config import AUTH_PASSWORD, AUTH_USERNAME, BASE_URL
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

def pytest_unconfigure(config):
    """Automatically build one consolidated Allure HTML report after all tests finish."""
    if getattr(config.option, "collectonly", False):
        return
    if os.getenv("AUTO_ALLURE_REPORT", "true").lower() != "true":
        return

    allure_dir = config.getoption("--alluredir", default=None)
    if not allure_dir:
        return

    results_dir = Path(allure_dir)
    if not results_dir.exists() or not any(results_dir.glob("*-result.json")):
        return

    # Populate Allure Environment widget automatically on both local and CI runs
    env_file = results_dir / "environment.properties"
    env_file.write_text(
        f"Base_URL={BASE_URL}\n"
        f"Python_Version={platform.python_version()}\n"
        f"OS={platform.system()} {platform.release()}\n"
        f"Framework=Pytest + Requests + JSONSchema\n",
        encoding="utf-8",
    )

    report_dir = results_dir.parent / "allure-report"
    shutil.rmtree(report_dir, ignore_errors=True)

    npx_bin = shutil.which("npx")
    allure_bin = shutil.which("allure")

    if npx_bin:
        cmd = [
            npx_bin,
            "--yes",
            "allure",
            "awesome",
            str(results_dir),
            "--single-file",
            "-o",
            str(report_dir),
        ]
    elif allure_bin:
        cmd = [
            allure_bin,
            "generate",
            str(results_dir),
            "--clean",
            "--single-file",
            "-o",
            str(report_dir),
        ]
    else:
        print(
            "\n[Allure] Skipped HTML build (neither 'npx' nor 'allure' found in PATH). "
            f"Raw results saved in: {results_dir}"
        )
        return

    result = subprocess.run(cmd, check=False)
    if result.returncode == 0:
        print(f"\n[Allure] Consolidated report generated: {report_dir / 'index.html'}")
    else:
        print(f"\n[Allure] Report generation exited with code {result.returncode}")