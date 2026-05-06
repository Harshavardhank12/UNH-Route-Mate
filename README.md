# RouteMate

A fixed-route commute-sharing web application for travelers between Manchester and Durham, New Hampshire.

## About

RouteMate connects UNH students and commuters who travel the same route. Drivers post rides with date, time, direction, and available seats. Riders browse and book seats. Simple carpooling for a fixed route.

## Features

- User registration with driver/rider distinction
- Login and logout with JWT cookie authentication
- Post rides (drivers only) with pickup/dropoff notes and pricing
- Browse rides with direction and date filters
- Book and cancel seats
- My Rides page for drivers to see passengers
- My Bookings page for riders to manage bookings
- Profile page to edit user details
- Automated tests with pytest

## Tech Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy ORM
- Jinja2 Templates
- HTML / CSS / JavaScript
- bcrypt + JWT for authentication

## Setup

1. Install dependencies:
pip install -r requirements.txt

2. Create MySQL database:
```sql
   CREATE DATABASE routemate;
```
3. Create a `.env` file:
DATABASE_URL=mysql+pymysql://root:yourpassword@localhost:3306/routemate
SECRET_KEY=your-secret-key

4. Run the app:
python -m uvicorn app:app --reload

5. Open http://127.0.0.1:8000

## Project Structure

├── docs/                  # Project documentation
├── models/                # SQLAlchemy database models
├── static/css/            # Stylesheets
├── templates/             # Jinja2 HTML templates
├── tests/                 # Automated tests
├── utils/                 # Auth helpers (hashing, JWT)
├── app.py                 # FastAPI application
├── database.py            # Database connection
├── .env                   # Environment variables (not in git)
├── .env.example           # Example environment config
└── requirements.txt       # Python dependencies

## Testing

The project includes 75 automated tests using pytest organized into four categories: page load tests (33), redirect tests (30), static file tests (6), and invalid route tests (6).

To run the tests:
python -m pytest tests/test_app.py -v
