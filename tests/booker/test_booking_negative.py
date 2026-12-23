import pytest
from jsonschema import validate
from clients.booker_client import BookerClient


def test_update_without_token_returns_403(created_booking, booking_payload):
    anonymous = BookerClient()                    # no token
    response = anonymous.update_booking(created_booking["id"], booking_payload)
    assert response.status_code == 403


def test_delete_without_token_returns_403(created_booking):
    anonymous = BookerClient()
    response = anonymous.delete_booking(created_booking["id"])
    assert response.status_code == 403


def test_update_with_invalid_token_returns_403(created_booking, booking_payload):
    fake = BookerClient()
    fake.token = "invalid-token-123"
    response = fake.update_booking(created_booking["id"], booking_payload)
    assert response.status_code == 403


def test_get_nonexistent_booking_returns_404(client):
    response = client.get_booking(99999999)
    assert response.status_code == 404


@pytest.mark.parametrize("missing_field", ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"])
def test_create_booking_with_missing_field(client, booking_payload, missing_field):
    bad_payload = dict(booking_payload)
    del bad_payload[missing_field]
    response = client.create_booking(bad_payload)
    assert response.status_code == 500            # this API returns 500, ideally it should be 400


booking_schema = {
    "type": "object",
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
    "properties": {
        "firstname": {"type": "string"},
        "lastname": {"type": "string"},
        "totalprice": {"type": "integer"},
        "depositpaid": {"type": "boolean"},
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
            "properties": {
                "checkin": {"type": "string"},
                "checkout": {"type": "string"},
            },
        },
    },
}


def test_get_booking_matches_schema(client, created_booking):
    response = client.get_booking(created_booking["id"])
    assert response.status_code == 200
    validate(instance=response.json(), schema=booking_schema)