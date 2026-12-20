"""Test data shared across the suite. All of it is made up or published practice data."""

# SauceDemo publishes this password for all of its practice users
PASSWORD = "secret_sauce"

API_BASE_URL = "https://restful-booker.herokuapp.com"

SAMPLE_BOOKING = {
    "firstname": "Test",
    "lastname": "User",
    "totalprice": 150,
    "depositpaid": True,
    "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
    "additionalneeds": "Breakfast",
}
