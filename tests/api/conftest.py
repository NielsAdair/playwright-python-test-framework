"""Fixtures for API tests against Restful-Booker, a practice API."""
import pytest

from data import API_BASE_URL, SAMPLE_BOOKING


@pytest.fixture(scope="session")
def api(playwright):
    context = playwright.request.new_context(
        base_url=API_BASE_URL,
        extra_http_headers={"Accept": "application/json"},
    )
    yield context
    context.dispose()


@pytest.fixture(scope="session")
def token(api) -> str:
    response = api.post("/auth", data={"username": "admin", "password": "password123"})
    assert response.ok, f"Auth failed: {response.status}"
    return response.json()["token"]


@pytest.fixture
def booking_id(api, token) -> int:
    """Create a fresh booking for a test, and clean it up afterward."""
    response = api.post("/booking", data=SAMPLE_BOOKING)
    assert response.ok
    new_id = response.json()["bookingid"]
    yield new_id
    api.delete(f"/booking/{new_id}", headers={"Cookie": f"token={token}"})
