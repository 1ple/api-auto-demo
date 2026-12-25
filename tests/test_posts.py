""" 正常路径 + 参数化"""

import json
from jsonschema import validate, ValidationError
import pytest
import yaml
from pathlib import Path

BASE_URL = "https://jsonplaceholder.typicode.com"
DATA = yaml.safe_load(
    (Path(__file__).parent.parent / "data" / "posts.yaml").read_text(encoding="utf-8")
)
POST_SCHEMA = json.loads(
    (Path(__file__).parent.parent / "data" / "post_schema.json").read_text(encoding="utf-8")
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

def assert_post_schema(data):
    try:
        validate(instance=data, schema=POST_SCHEMA)
    except ValidationError as e:
        pytest.fail(f"post schema validation failed: {e.message}\nresponse={data}")

def test_create_post_title_matches(api_session):
    payload = build_post_payload(title="my-test-post")
    response = api_session.post("/posts", json=payload)

    assert response.status_code == 201
    created = response.json()
    assert created["title"] == payload["title"]
    assert created["body"] == payload["body"]
    assert created["userId"] == payload["userId"]
    assert_post_schema(created)
@pytest.mark.parametrize(
    "case",
    POST_CASES,
    ids = [f"post-{c['id']}-{c['expect_status']}" for c in POST_CASES],
)
def test_get_post_by_id(api_session, case):
    response = api_session.get(f"/posts/{case['id']}")
    assert response.status_code == case["expect_status"]
    
    if case["expect_status"] == 200:
        data = response.json()
        assert data["id"] == case["id"]             #业务字段
        assert isinstance(data["title"], str) and data["title"]
        assert_post_schema(data)                    #schema结构


