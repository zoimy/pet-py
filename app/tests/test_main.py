from fastapi.testclient import TestClient
from app.main import app
import pytest


client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "subscription-tracker-api"}

def test_register_user():
    payload = {"email": "test@mail.ru", "password": "test123"}
    response = client.post("/register", json=payload)

    assert response.status_code in [200, 400]


def test_create_subscription():
    email = "test_sub@mail.ru"
    password = "testpassword123"
    client.post("/register", json={"email": email, "password": password})

    login_payload = {"username": email, "password": password}
    login_response = client.post("/login", data=login_payload)

    assert login_response.status_code == 200, f"Login failed: {login_response.text}"

    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    sub_data = {"name": "Netflix", "price": 10}
    response = client.post("/subscriptions", json=sub_data, headers=headers)

    assert response.status_code == 200


def test_update_subscription():
    test_email = "update_test@mail.ru"
    test_pass = "test123"

    client.post("/register", json={"email": test_email, "password": test_pass})

    payload = {"username": test_email, "password": test_pass}
    login_res = client.post("/login", data=payload)

    assert login_res.status_code == 200, f"Login failed: {login_res.text}"
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    client.post("/subscriptions", json={"name": "OldService", "price": 5}, headers=headers)

    update_data = {"name": "NewService", "price": 15}
    response = client.put("/subscriptions/OldService", json=update_data, headers=headers)

    assert response.status_code == 200
    assert response.json()["message"] == "Subscription updated successfully"