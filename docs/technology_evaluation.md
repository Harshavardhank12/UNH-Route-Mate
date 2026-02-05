# Technology Evaluation and Feasibility Study

## Introduction
Routemate is a web-based commute sharing application designed for people traveling between Manchester and Durham, New Hampshire. The application focuses on fixed routes and fixed schedules, allowing users to find or offer rides to others traveling in the same direction. This document evaluates the technology choices and feasibility of implementing Routemate as a master’s-level project.


## Backend Framework Evaluation

### Flask
Flask is a lightweight Python web framework that is easy to set up and flexible to use. It is suitable for small to medium-sized applications and allows developers to add only the components they need.

**Advantages:**
- Simple and easy to learn
- Lightweight and flexible
- Suitable for rapid development
- Ideal for academic projects and prototypes

### Django
Django is a full-featured Python web framework that includes many built-in components such as authentication and admin panels.

**Advantages:**
- Built-in features for large applications
- Strong security support

**Limitations for this project:**
- Heavier framework than required
- More complex setup for a small MVP

**Decision:**  
Flask is selected because Routemate requires a simple backend to support core features without unnecessary complexity.


## Database Evaluation

### SQLite
SQLite is a lightweight, file-based database that does not require a separate server.

**Advantages:**
- Easy to set up
- No additional configuration required
- Suitable for development and small-scale applications

### PostgreSQL
PostgreSQL is a powerful relational database commonly used in production systems.

**Advantages:**
- Highly scalable
- Strong performance for large datasets

**Limitations for this project:**
- Requires additional setup and configuration
- Overkill for an initial MVP

**Decision:**  
SQLite is chosen for the initial version of Routemate due to its simplicity and suitability for development and academic use.


## Web Application vs Mobile Application
Routemate is designed as a web application to ensure accessibility across devices without requiring users to install a mobile app. A web-based solution also simplifies development and deployment for a master’s project with limited time.


## Feasibility Analysis
The project is feasible within the given timeline as it focuses on core features such as ride listing and matching for fixed routes. Advanced features like payments and real-time tracking are intentionally excluded from the MVP.


## Conclusion
The selected technology stack (Flask and SQLite) is appropriate for building Routemate as a reliable, simple, and maintainable commute-sharing application for fixed routes between Manchester and Durham, NH.
