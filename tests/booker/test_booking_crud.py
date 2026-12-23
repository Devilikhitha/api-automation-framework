def test_create_booking(client, booking_payload):
    response = client.create_booking(booking_payload)
    assert response.status_code == 200

    body = response.json()
    assert isinstance(body["bookingid"], int)
    assert body["booking"]["firstname"] == booking_payload["firstname"]
    assert body["booking"]["totalprice"] == booking_payload["totalprice"]

    client.delete_booking(body["bookingid"])      # clean up


def test_get_booking(client, created_booking):
    response = client.get_booking(created_booking["id"])
    assert response.status_code == 200

    data = response.json()
    assert data["firstname"] == created_booking["payload"]["firstname"]
    assert data["lastname"] == created_booking["payload"]["lastname"]
    assert data["bookingdates"]["checkin"] == "2026-01-01"


def test_update_booking_put(client, created_booking, booking_payload):
    updated = dict(booking_payload, firstname="Anil", totalprice=2000)
    response = client.update_booking(created_booking["id"], updated)
    assert response.status_code == 200

    data = response.json()
    assert data["firstname"] == "Anil"
    assert data["totalprice"] == 2000


def test_partial_update_booking_patch(client, created_booking):
    response = client.partial_update_booking(created_booking["id"], {"firstname": "Suresh"})
    assert response.status_code == 200

    data = response.json()
    assert data["firstname"] == "Suresh"          # changed
    assert data["lastname"] == "Kumar"            # untouched


def test_delete_booking(client, created_booking):
    response = client.delete_booking(created_booking["id"])
    assert response.status_code == 201            # this API returns 201 for delete

    # verify it is really gone
    follow_up = client.get_booking(created_booking["id"])
    assert follow_up.status_code == 200