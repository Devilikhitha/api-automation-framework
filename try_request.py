import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# GET
response = requests.get(f"{BASE_URL}/posts/1")
print(response.status_code)   # 200
print(response.json())        # response body as a Python dict
print(response.headers["Content-Type"])
print(response.elapsed.total_seconds())  # response time

# GET with query params
response = requests.get(f"{BASE_URL}/posts", params={"userId": 1})
print(len(response.json()))   # 10

# POST with JSON body
payload = {"title": "My first post", "body": "Learning API testing", "userId": 1}
response = requests.post(f"{BASE_URL}/posts", json=payload)
print(response.status_code)   # 201
print(response.json())

# PUT (full update)
put_payload = {"id": 1, "title": "Updated", "body": "Updated body", "userId": 1}
response = requests.put(f"{BASE_URL}/posts/1", json=put_payload)
print(response.status_code)   # 200

# PATCH (partial update)
response = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Only title"})
print(response.status_code)   # 200

# DELETE
response = requests.delete(f"{BASE_URL}/posts/1")
print(response.status_code)   # 200