import requests


class BookerClient:
    def __init__(self, base_url="https://restful-booker.herokuapp.com", timeout=30):
        self.base_url = base_url
        self.timeout = timeout
        self.token = None
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json",
        })

    def _auth_headers(self):
        if self.token:
            return {"Cookie": f"token={self.token}"}
        return {}

    def create_token(self, username="admin", password="password123"):
        return self.session.post(
            f"{self.base_url}/auth",
            json={"username": username, "password": password},
            timeout=self.timeout,
        )

    def create_booking(self, payload):
        return self.session.post(
            f"{self.base_url}/booking", json=payload, timeout=self.timeout
        )

    def get_booking(self, booking_id):
        return self.session.get(
            f"{self.base_url}/booking/{booking_id}", timeout=self.timeout
        )

    def update_booking(self, booking_id, payload):
        return self.session.put(
            f"{self.base_url}/booking/{booking_id}",
            json=payload,
            headers=self._auth_headers(),
            timeout=self.timeout,
        )

    def partial_update_booking(self, booking_id, payload):
        return self.session.patch(
            f"{self.base_url}/booking/{booking_id}",
            json=payload,
            headers=self._auth_headers(),
            timeout=self.timeout,
        )

    def delete_booking(self, booking_id):
        return self.session.delete(
            f"{self.base_url}/booking/{booking_id}",
            headers=self._auth_headers(),
            timeout=self.timeout,
        )