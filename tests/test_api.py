import pytest
import json
import os
from backend.app import app
from backend.database.storage import DATABASE_FILE

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

@pytest.fixture(autouse=True)
def clean_database():
    # Clean up before each test
    if os.path.exists(DATABASE_FILE):
        os.remove(DATABASE_FILE)

def test_send_message_success(client):
    response = client.post('/chat', json={'message': 'oi'})
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'response' in data
    assert data['response'] == 'Olá! Como posso ajudar?'

def test_send_message_error_empty(client):
    response = client.post('/chat', json={})
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'error' in data

def test_send_message_error_no_message(client):
    response = client.post('/chat', json={'other': 'data'})
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'error' in data

def test_get_history(client):
    # Send a message first
    client.post('/chat', json={'message': 'oi'})
    response = client.get('/chat')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data) == 2  # user and bot messages
    assert data[0]['type'] == 'user'
    assert data[1]['type'] == 'bot'