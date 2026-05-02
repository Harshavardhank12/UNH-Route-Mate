from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


# ============================================
# PUBLIC PAGE LOAD TESTS (30)
# ============================================

# --- Home Page Tests ---
def test_home_page_loads():
    response = client.get("/")
    assert response.status_code == 200

def test_home_page_contains_routemate():
    response = client.get("/")
    assert "RouteMate" in response.text

def test_home_page_contains_hero_text():
    response = client.get("/")
    assert "Share the ride" in response.text

def test_home_page_contains_signup_link():
    response = client.get("/")
    assert "/register" in response.text

def test_home_page_contains_login_link():
    response = client.get("/")
    assert "/login" in response.text

def test_home_page_contains_how_it_works():
    response = client.get("/")
    assert "How It Works" in response.text

def test_home_page_contains_manchester():
    response = client.get("/")
    assert "Manchester" in response.text

def test_home_page_contains_durham():
    response = client.get("/")
    assert "Durham" in response.text

def test_home_page_has_navbar():
    response = client.get("/")
    assert "navbar" in response.text

def test_home_page_has_css_link():
    response = client.get("/")
    assert "style.css" in response.text

def test_home_page_content_type():
    response = client.get("/")
    assert "text/html" in response.headers["content-type"]

def test_home_page_has_brand_link():
    response = client.get("/")
    assert "brand" in response.text

def test_home_page_has_get_started_button():
    response = client.get("/")
    assert "Get Started" in response.text or "/register" in response.text

# --- Register Page Tests ---
def test_register_page_loads():
    response = client.get("/register")
    assert response.status_code == 200

def test_register_page_contains_full_name_field():
    response = client.get("/register")
    assert "full_name" in response.text

def test_register_page_contains_email_field():
    response = client.get("/register")
    assert "email" in response.text

def test_register_page_contains_password_field():
    response = client.get("/register")
    assert "password" in response.text

def test_register_page_contains_phone_field():
    response = client.get("/register")
    assert "phone" in response.text

def test_register_page_contains_driver_checkbox():
    response = client.get("/register")
    assert "is_driver" in response.text

def test_register_page_contains_car_model_field():
    response = client.get("/register")
    assert "car_model" in response.text

def test_register_page_contains_car_color_field():
    response = client.get("/register")
    assert "car_color" in response.text

def test_register_page_contains_license_plate_field():
    response = client.get("/register")
    assert "license_plate" in response.text

def test_register_page_contains_submit_button():
    response = client.get("/register")
    assert "submit" in response.text.lower() or "Create Account" in response.text

def test_register_page_has_login_link():
    response = client.get("/register")
    assert "/login" in response.text

def test_register_page_has_css_link():
    response = client.get("/register")
    assert "style.css" in response.text

def test_register_page_content_type():
    response = client.get("/register")
    assert "text/html" in response.headers["content-type"]

# --- Login Page Tests ---
def test_login_page_loads():
    response = client.get("/login")
    assert response.status_code == 200

def test_login_page_contains_email_field():
    response = client.get("/login")
    assert "email" in response.text

def test_login_page_contains_password_field():
    response = client.get("/login")
    assert "password" in response.text

def test_login_page_contains_submit_button():
    response = client.get("/login")
    assert "submit" in response.text.lower() or "Log In" in response.text

def test_login_page_has_register_link():
    response = client.get("/login")
    assert "/register" in response.text

def test_login_page_has_css_link():
    response = client.get("/login")
    assert "style.css" in response.text

def test_login_page_content_type():
    response = client.get("/login")
    assert "text/html" in response.headers["content-type"]


# ============================================
# PROTECTED PAGE REDIRECT TESTS (30)
# ============================================

# --- GET Redirect Tests ---
def test_dashboard_redirects_without_login():
    response = client.get("/dashboard", follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_dashboard_redirects_to_login():
    response = client.get("/dashboard", follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

def test_post_ride_redirects_without_login():
    response = client.get("/post-ride", follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_post_ride_redirects_to_correct_page():
    response = client.get("/post-ride", follow_redirects=True)
    assert "login" in response.url.path or "dashboard" in response.url.path

def test_browse_redirects_without_login():
    response = client.get("/browse", follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_browse_redirects_to_login():
    response = client.get("/browse", follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

def test_my_bookings_redirects_without_login():
    response = client.get("/my-bookings", follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_my_bookings_redirects_to_login():
    response = client.get("/my-bookings", follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

def test_my_rides_redirects_without_login():
    response = client.get("/my-rides", follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_my_rides_redirects_to_login():
    response = client.get("/my-rides", follow_redirects=True)
    assert "login" in response.url.path or "dashboard" in response.url.path

def test_profile_redirects_without_login():
    response = client.get("/profile", follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_profile_redirects_to_login():
    response = client.get("/profile", follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

def test_logout_redirects():
    response = client.get("/logout", follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_logout_redirects_to_home():
    response = client.get("/logout", follow_redirects=True)
    assert response.status_code == 200

# --- POST Redirect Tests ---
def test_post_ride_post_without_login():
    response = client.post("/post-ride", follow_redirects=False)
    assert response.status_code in [303, 307, 302, 422]

def test_book_ride_without_login():
    response = client.post("/book-ride", data={"ride_id": 1}, follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_book_ride_redirects_to_login():
    response = client.post("/book-ride", data={"ride_id": 1}, follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

def test_cancel_booking_without_login():
    response = client.post("/cancel-booking", data={"booking_id": 1}, follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_cancel_booking_redirects_to_login():
    response = client.post("/cancel-booking", data={"booking_id": 1}, follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

def test_cancel_ride_without_login():
    response = client.post("/cancel-ride", data={"ride_id": 1}, follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_cancel_ride_redirects_to_login():
    response = client.post("/cancel-ride", data={"ride_id": 1}, follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

def test_profile_update_without_login():
    response = client.post("/profile", data={"full_name": "Test"}, follow_redirects=False)
    assert response.status_code in [303, 307, 302]

def test_profile_update_redirects_to_login():
    response = client.post("/profile", data={"full_name": "Test"}, follow_redirects=True)
    assert "login" in response.url.path or "Log In" in response.text

# --- Form Validation Tests ---
def test_register_empty_form():
    response = client.post("/register", follow_redirects=False)
    assert response.status_code == 422

def test_login_empty_form():
    response = client.post("/login", follow_redirects=False)
    assert response.status_code == 422

def test_register_missing_password():
    response = client.post("/register", data={"full_name": "Test", "email": "test@test.com"}, follow_redirects=False)
    assert response.status_code == 422

def test_login_missing_password():
    response = client.post("/login", data={"email": "test@test.com"}, follow_redirects=False)
    assert response.status_code == 422

def test_register_missing_email():
    response = client.post("/register", data={"full_name": "Test", "password": "pass123"}, follow_redirects=False)
    assert response.status_code == 422

def test_login_missing_email():
    response = client.post("/login", data={"password": "pass123"}, follow_redirects=False)
    assert response.status_code == 422

def test_book_ride_missing_ride_id():
    response = client.post("/book-ride", data={}, follow_redirects=False)
    assert response.status_code in [303, 307, 302, 422]


# ============================================
# STATIC FILE TESTS (6)
# ============================================

def test_css_file_loads():
    response = client.get("/static/css/style.css")
    assert response.status_code == 200

def test_css_file_content_type():
    response = client.get("/static/css/style.css")
    assert "text/css" in response.headers["content-type"]

def test_css_contains_navbar_styles():
    response = client.get("/static/css/style.css")
    assert "navbar" in response.text

def test_css_contains_btn_styles():
    response = client.get("/static/css/style.css")
    assert "btn" in response.text

def test_css_contains_form_styles():
    response = client.get("/static/css/style.css")
    assert "form" in response.text

def test_css_contains_auth_styles():
    response = client.get("/static/css/style.css")
    assert "auth" in response.text


# ============================================
# INVALID ROUTE TESTS (6)
# ============================================

def test_invalid_route_returns_404():
    response = client.get("/nonexistent-page")
    assert response.status_code == 404

def test_admin_route_returns_404():
    response = client.get("/admin")
    assert response.status_code == 404

def test_settings_route_returns_404():
    response = client.get("/settings")
    assert response.status_code == 404

def test_api_route_returns_404():
    response = client.get("/api/users")
    assert response.status_code == 404

def test_invalid_post_route():
    response = client.post("/nonexistent", follow_redirects=False)
    assert response.status_code in [404, 405]

def test_invalid_delete_route():
    response = client.delete("/delete-user", follow_redirects=False)
    assert response.status_code in [404, 405]