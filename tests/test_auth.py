import pytest
from app import app, db


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
        yield client
        with app.app_context():
            db.drop_all()
def test_register_success(client):
    response = client.post("/register", json={
        "user_name": "testuser",
        "email": "test@example.com",
        "password": "testpass123"
    })
   
    assert response.status_code == 201
def test_register_duplicate_email(client):
    client.post("/register", json={
        "user_name": "user1", "email": "dup@example.com", "password": "pass123"
    })
    response = client.post("/register", json={
        "user_name": "user2", "email": "dup@example.com", "password": "pass456"
    })
    assert response.status_code == 400


def test_login_success(client):
    client.post("/register", json={
        "user_name": "loginuser", "email": "login@example.com", "password": "pass123"
    })
    response = client.post("/login", json={
        "email": "login@example.com", "password": "pass123"
    })
    assert response.status_code == 200
    assert "access_token" in response.get_json()


def test_login_wrong_password(client):
    client.post("/register", json={
        "user_name": "loginuser2", "email": "login2@example.com", "password": "pass123"
    })
    response = client.post("/login", json={
        "email": "login2@example.com", "password": "wrongpassword"
    })
    assert response.status_code == 401