"""
异常/边界
"""

def test_get_nonexistent_post_returns_404(api_session):
    response = api_session.get("/posts/999999")
    assert response.status_code == 404
    assert response.json() == {}

def test_get_invalid_format_returns_404(api_session):
    response = api_session.get("/posts/abc")
    assert response.status_code == 404

def test_create_post_with_empty_body(api_session):
    response = api_session.post("/posts", json={})
    assert response.status_code == 201
    data = response.json()
    assert "id" in data
    assert isinstance(data["id"], int)
    assert "title" not in data

def test_create_post_missing_title(api_session):
    payload = {"body": "only_body", "userId": 1}
    response = api_session.post("/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert "title" not in data
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]

def test_create_post_with_very_long_title(api_session):
    long_title = "x" * 10000
    payload = {"title": long_title, "body": "b", "userId": 1}
    response = api_session.post("/posts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == long_title
    assert len(data["title"]) == 10000