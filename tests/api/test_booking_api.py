import pytest

from data import SAMPLE_BOOKING

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_create_booking_returns_id_and_echoes_data(api):
    response = api.post("/booking", data=SAMPLE_BOOKING)

    assert response.status == 200
    body = response.json()
    assert isinstance(body["bookingid"], int)
    assert body["booking"] == SAMPLE_BOOKING


def test_get_booking_returns_saved_data(api, booking_id):
    response = api.get(f"/booking/{booking_id}")

    assert response.status == 200
    assert response.json() == SAMPLE_BOOKING


def test_update_booking_with_valid_token(api, token, booking_id):
    updated = {**SAMPLE_BOOKING, "firstname": "Updated", "totalprice": 200}
    response = api.put(
        f"/booking/{booking_id}",
        data=updated,
        headers={"Cookie": f"token={token}"},
    )

    assert response.status == 200
    # Confirm the change was actually saved, not just echoed back
    saved = api.get(f"/booking/{booking_id}").json()
    assert saved["firstname"] == "Updated"
    assert saved["totalprice"] == 200


def test_update_booking_without_valid_token_is_forbidden(api, booking_id):
    response = api.put(
        f"/booking/{booking_id}",
        data=SAMPLE_BOOKING,
        headers={"Cookie": "token=not-a-real-token"},
    )
    assert response.status == 403


def test_deleted_booking_is_gone(api, token, booking_id):
    response = api.delete(f"/booking/{booking_id}", headers={"Cookie": f"token={token}"})
    # Restful-Booker answers 201 here; 200 or 204 would be more conventional
    assert response.status in (200, 201, 204)

    assert api.get(f"/booking/{booking_id}").status == 404


def test_get_missing_booking_returns_404(api):
    assert api.get("/booking/999999999").status == 404


@pytest.mark.xfail(reason="Known defect: API returns 500 instead of 400 for a booking with missing fields")
def test_create_booking_with_missing_fields_returns_400(api):
    response = api.post("/booking", data={"firstname": "Only"})
    assert response.status == 400
