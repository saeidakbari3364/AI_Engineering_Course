def test_api_health_returns_ok(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json() == {'status': 'ok'}


def test_echo_request_returns_ok(client):
    response = client.post("/echo", json={'message': 'engine 10 failed'})
    assert response.status_code == 200
    assert response.json() == {'message': 'engine 10 failed'}


def test_echo_request_returns_not_ok(client):
    response = client.post("/echo", json={'message': ''})
    assert response.status_code == 422
