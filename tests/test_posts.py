import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1
    assert isinstance(data["userId"], int)
    assert "title" in data
    assert data["title"] != ""


def test_get_all_posts():
    response = requests.get(f"{BASE_URL}/posts", timeout=10)
    assert response.status_code == 200
    assert len(response.json()) == 100


def test_get_posts_by_user():
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=10)
    assert response.status_code == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == 1 for post in posts)


def test_get_invalid_post_returns_404():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=10)
    assert response.status_code == 404


def test_create_post():
    payload = {"title": "My post", "body": "Some text", "userId": 1}
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=10)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert "id" in data


def test_response_time_under_2_seconds():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.elapsed.total_seconds() < 2


def test_content_type_is_json():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert "application/json" in response.headers["Content-Type"]

def test_chain_post_to_comments():
    # Step 1: get posts of user 1
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1}, timeout=10)
    assert response.status_code == 200
    posts = response.json()
    post_id = posts[0]["id"]

    # Step 2: use that id in the next request
    response = requests.get(f"{BASE_URL}/posts/{post_id}/comments", timeout=10)
    assert response.status_code == 200
    comments = response.json()
    assert len(comments) > 0
    assert comments[0]["postId"] == post_id

def test_get_post_with_fixtures(base_url, api_session):
    response = api_session.get(f"{base_url}/posts/1", timeout=10)
    assert response.status_code == 200
    assert response.json()["id"] == 1