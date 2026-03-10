# Routemate — Backend Prototype

This repository contains the working prototype for Routemate, a fixed-route commute-sharing application for travelers between Manchester and Durham, New Hampshire.

## Current Functionality

- FastAPI backend with MySQL database connection
- User registration with driver/rider distinction
- Login and logout with JWT cookie-based authentication
- Password hashing using bcrypt
- Landing page with project overview
- Signup and login pages with form validation
- Basic dashboard page after login

## Tech Stack

- Python
- FastAPI
- MySQL
- SQLAlchemy ORM
- Jinja2 Templates
- HTML / CSS / JavaScript

## How to Run

1. Install dependencies:
```
   pip install -r requirements.txt
```

2. Make sure MySQL is running and create the database:
```sql
   CREATE DATABASE routemate;
```

3. Update the password in `database.py` with your MySQL root password.

4. Start the server:
```
   uvicorn app:app --reload
```

5. Open `http://127.0.0.1:8000` in your browser.

## Project Structure
```
├── docs/                  # Project documentation
├── models/                # SQLAlchemy database models
├── static/css/            # Stylesheets
├── templates/             # Jinja2 HTML templates
├── utils/                 # Auth helpers (hashing, JWT)
├── app.py                 # FastAPI application
├── database.py            # Database connection
└── requirements.txt       # Python dependencies
