import pytest
from clients.booker_client import BookerClient


@pytest.fixture(scope="session")
def token():
    """Log in once for the whole run and return the token."""
    response = BookerClient().create_token()
    assert response.status_code == 200
    body = response.json()
    assert "token" in body, f"Login failed: {body}"   # API returns 200 even for bad login
    return body["token"]


@pytest.fixture
def client(token):
    """A logged-in client."""
    c = BookerClient()
    c.token = token
    return c


@pytest.fixture
def booking_payload():
    """Fresh test data for every test."""
    return {
        "firstname": "Ravi",
        "lastname": "Kumar",
        "totalprice": 1500,
        "depositpaid": True,
        "bookingdates": {"checkin": "2026-01-01", "checkout": "2026-01-05"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(client, booking_payload):
    """Create a booking before the test and delete it after."""
    response = client.create_booking(booking_payload)
    assert response.status_code == 200
    booking_id = response.json()["bookingid"]
    yield {"id": booking_id, "payload": booking_payload}
    client.delete_booking(booking_id)     # cleanup, we ignore the response