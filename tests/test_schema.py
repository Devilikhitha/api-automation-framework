import requests
from jsonschema import validate

BASE_URL = "https://jsonplaceholder.typicode.com"

post_schema = {
    "type": "object",
    "required": ["userId", "id", "title", "body"],
    "properties": {
        "userId": {"type": "integer"},
        "id": {"type": "integer"},
        "title": {"type": "string"},
        "body": {"type": "string"},
    },
}


def test_single_post_schema():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200
    validate(instance=response.json(), schema=post_schema)


def test_all_posts_schema():
    response = requests.get(f"{BASE_URL}/posts", timeout=10)
    list_schema = {"type": "array", "items": post_schema}
    validate(instance=response.json(), schema=list_schema)