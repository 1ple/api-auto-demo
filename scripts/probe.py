# scripts/probe.py
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def show(label, response):
    print(f"=== {label} ===")
    print("status:", response.status_code)
    print("content-type:", response.headers.get("Content-Type"))
    print("body:", response.json())

if __name__ == "__main__":
    show("empty body", requests.post(f"{BASE_URL}/posts", json={}))
    show("missing title", requests.post(f"{BASE_URL}/posts", json={"body": "b", "userId": 1}))
    show("nonexistent", requests.get(f"{BASE_URL}/posts/999999"))