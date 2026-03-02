from app.main import create_app


def test_health_endpoint():
    app = create_app()
    client = app.test_client()
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json()['status'] == 'ok'


def test_channels_endpoint_shape():
    app = create_app()
    client = app.test_client()
    response = client.get('/api/channels')
    assert response.status_code == 200
    payload = response.get_json()
    assert 'channels' in payload
    assert len(payload['channels']) >= 1


def test_add_item_validates_payload():
    app = create_app()
    client = app.test_client()
    response = client.post('/api/channels/ops-readiness/items', json={})
    assert response.status_code == 400


def test_add_item_success():
    app = create_app()
    client = app.test_client()
    response = client.post('/api/channels/ops-readiness/items', json={'text': 'Runbook updated'})
    assert response.status_code == 200
    payload = response.get_json()
    assert payload['ok'] is True
    assert 'Runbook updated' in payload['channel']['items']
