from fastapi.testclient import TestClient
from main import app
from dependencies import get_db,verify_token

client= TestClient(app)

def test_get_todos_no_auth():
    response= client.get('/todos')
    assert response.status_code == 200
    assert response.json()== []

def test_create_todo_without_token():
    """POST without token should fail"""
    response = client.post("/todos/", json={"id": 1, "title": "Test", "completed": False})
    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid authentication token"

def test_create_todo_with_fake_token():
    """POST with overridden auth - no real token needed"""
    def fake_verify_token():
        return 'fake-token'
    
    app.dependency_overrides[verify_token]=fake_verify_token
    
    response = client.post('/todos/', json={"id": 1, "title": "Test", "completed": False})
    assert response.status_code == 201
    assert response.json()['user'] == 'testuser'
    
    app.dependency_overrides = {}

def test_create_and_get_todo():
    """Full flow test with overridden dependencies"""
    fake_db= []
    
    def fake_verify_token():
        return 'fake-token'
    
    def fake_get_db():
        yield fake_db
    
    app.dependency_overrides[get_db]=fake_get_db
    app.dependency_overrides[verify_token] = fake_verify_token
    
    response =client.post('/todos/',json={"id": 1, "title": "Test", "completed": False})
    assert response.status_code == 201
    
    response= client.get('/todos/')
    assert response.status_code == 200
    assert response.json()[0]['title'] =="Test"
    app.dependency_overrides = {}