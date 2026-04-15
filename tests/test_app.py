from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "RouteMate" in response.text


def test_register_page():
    response = client.get("/register")
    assert response.status_code == 200
    assert "Sign Up" in response.text or "Join" in response.text


def test_login_page():
    response = client.get("/login")
    assert response.status_code == 200
    assert "Log In" in response.text or "Welcome" in response.text


def test_dashboard_redirect_without_login():
    response = client.get("/dashboard", follow_redirects=False)
    assert response.status_code == 303 or response.status_code == 307


def test_post_ride_redirect_without_login():
    response = client.get("/post-ride", follow_redirects=False)
    assert response.status_code == 303 or response.status_code == 307


def test_browse_redirect_without_login():
    response = client.get("/browse", follow_redirects=False)
    assert response.status_code == 303 or response.status_code == 307