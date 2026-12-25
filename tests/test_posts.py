""" 正常路径 + 参数化"""


import pytest
import yaml
from pathlib import Path

BASE_URL = "https://jsonplaceholder.typicode.com"
DATA = yaml.safe_load(
    (Path(__file__).parent.parent / "data" / "posts.yaml").read_text(encoding="utf-8")
)
POST_CASES = DATA["post_ids"]

def build_post_payload(title = "day2_title", body = "day2_body", user_id = 1):
    """函数定义+参数：构造post请求体，返回一个dict"""
    payload = {
        "title" : title,
        "body" : body,
        "userId" : user_id,
    }
    return payload

# def parse_post_ids(response):

#     try:
#         data = response.json()
#     except ValueError:
#         print("Invalid JSON")
#         return []

#     if isinstance(data, dict):
#         items = [data]
#     else:
#         items = data

#     ids = []
#     for item in items:
#         if isinstance(item, dict) and "id" in item:
#             ids.append(item["id"])

#     return ids

# def test_get_post_1(api_session):
#     response = api_session.get("/posts/1")
#     assert response.status_code == 200
#     data = response.json()
#     assert data["id"] == 1

def test_create_post_title_matches(api_session):
    payload = build_post_payload(title="my-test-post")
    response = api_session.post("/posts", json=payload)
    assert response.status_code == 201
    assert response.headers["Content-Type"].startswith("application/json")

    created = response.json()
    assert created["title"] == payload["title"]
    assert created["body"] == payload["body"]
    assert created["userId"] == payload["userId"]
    assert isinstance(created["id"], int)

@pytest.mark.parametrize(
    "case",
    POST_CASES,
    ids = [f"post-{c["id"]}-{c["expect_status"]}" for c in POST_CASES],
)
def test_get_post_by_id(api_session, case):
    response = api_session.get(f"/posts/{case["id"]}")

    assert response.status_code == case["expect_status"]
    
    if case["expect_status"] == 200:
        data = response.json()
        assert data["id"] == case["id"]
        assert isinstance(data["title"], str) and data["title"]
        assert isinstance(data["body"], str)
        assert isinstance(data["userId"], int)


