# Routemate – Backend Prototype

This repository contains the initial backend prototype for Routemate, a fixed-route commute-sharing application between Manchester and Durham, New Hampshire. The purpose of this prototype is to validate the technical feasibility of using Flask and SQLite within the defined project scope. It is intentionally minimal and does not include full application features.

## Current Functionality

- Basic Flask application setup
- Root endpoint (`/`) to confirm the server is running
- SQLite database connection
- Test endpoint (`/db-test`) to validate database connectivity

## How to Run the Application

1. Create a virtual environment: `python -m venv venv`
2. Activate it:
   - Windows: `venv\Scripts\activate`
   - macOS: `source venv/bin/activate`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python app.py`
4. Open a browser and visit: `http://127.0.0.1:5000/` 
5. To test database connectivity: `http://127.0.0.1:5000/db-test` 


## Note
This prototype is an initial step to confirm that the backend works correctly. Additional features such as ride creation, search, and matching logic will be implemented in later review cycles.
