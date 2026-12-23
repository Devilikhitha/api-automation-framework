import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


@pytest.mark.parametrize("post_id", [1, 2, 50, 100])
def test_get_valid_posts(post_id):
    response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)
    assert response.status_code == 201
    assert response.json()["id"] == post_id


@pytest.mark.parametrize(
    "post_id, expected_status",
    [
        (1, 200),
        (100, 200),
        (101, 404),
        (9999, 404),
    ],
)
def test_post_status_codes(post_id, expected_status):
    response = requests.get(f"{BASE_URL}/posts/{post_id}", timeout=10)
    assert response.status_code == expected_status