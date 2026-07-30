import pytest
from app import app, db
from models.user import User
from models.ticket import db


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
def get_token(client, email, password):
    response = client.post("/login", json={"email": email, "password": password})
    return response.get_json()["access_token"]


def test_delete_ticket_requires_admin(client):
    # Register a regular customer
    client.post("/register", json={
        "user_name": "cust", "email": "cust@example.com", "password": "pass123"
    })
    token = get_token(client, "cust@example.com", "pass123")

    # Customer creates a ticket
    create_response = client.post("/tickets",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "customer_name": "Cust", "email": "cust@example.com",
            "issue": "Test issue", "priority": "Low"
        }
    )
    ticket_id = create_response.get_json()["ticket_id"]

    # Customer (non-admin) tries to delete it — should be forbidden
    delete_response = client.delete(f"/tickets/{ticket_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert delete_response.status_code == 403

def test_delete_ticket_as_admin(client):
    # Register an admin user
    client.post("/register", json={
        "user_name": "admin", "email": "admin@example.com", "password": "pass123"
    })

    # Manually promote them to Admin directly in the database
    with app.app_context():
        user = User.query.filter_by(email="admin@example.com").first()
        user.role = "Admin"
        db.session.commit()

    token = get_token(client, "admin@example.com", "pass123")

    # Create a ticket (as this same admin, for simplicity)
    create_response = client.post("/tickets",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "customer_name": "Test", "email": "admin@example.com",
            "issue": "Test issue", "priority": "Low"
        }
    )
    ticket_id = create_response.get_json()["ticket_id"]

    # Admin deletes it — should succeed
    delete_response = client.delete(f"/tickets/{ticket_id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert delete_response.status_code == 200