import requests

def test_public_api():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    res = requests.get(url)
    assert res.status_code == 200
    assert "userId" in res.json()