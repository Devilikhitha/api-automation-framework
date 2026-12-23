import requests

BEARER_URL = "https://httpbin.org/bearer"


def test_bearer_token_valid():
    headers = {"Authorization": "Bearer my-test-token-123"}
    response = requests.get(BEARER_URL, headers=headers, timeout=10)
    assert response.status_code == 200
    assert response.json()["authenticated"] is True
    assert response.json()["token"] == "my-test-token-123"


def test_bearer_token_missing():
    response = requests.get(BEARER_URL, timeout=10)
    assert response.status_code == 401