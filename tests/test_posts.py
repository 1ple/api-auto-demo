import requests

BASE_URL = 'https://jsonplaceholder.typicode.com'

def build_post_payload(title = 'day2_title', body = 'day2_body', user_id = 1):
    """函数定义+参数：构造post请求体，返回一个dict"""
    payload = {
        'title' : title,
        'body' : body,
        'userId' : user_id,
    }
    return payload

def parse_post_ids(response):

    try:
        data = response.json()
    except ValueError:
        print('Invalid JSON')
        return []

    if isinstance(data, dict):
        items = [data]
    else:
        items = data

    ids = []
    for item in items:
        if isinstance(item, dict) and 'id' in item:
            ids.append(item['id'])

    return ids

def test_get_post_1():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200
    data = response.json()
    assert data['id'] == 1

def test_create_post_title_matches():
    payload = build_post_payload(title="Test Post")
    response = requests.post(f"{BASE_URL}/posts", json=payload)
    assert response.status_code == 201
    created = response.json()
    assert created['title'] == payload['title']
    assert created['body'] == payload['body']
    assert created['userId'] == payload['userId']
    


