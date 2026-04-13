# Technology Evaluation and Feasibility Study

## Introduction

Routemate is a web-based commute-sharing application designed for individuals traveling between Manchester and Durham, New Hampshire. The platform focuses on fixed routes and predictable schedules rather than on-demand ride-hailing. This document evaluates the selected technologies and assesses whether the proposed system is technically feasible within the scope of a master’s-level academic project.

## Backend Framework Evaluation

### Flask

Flask is a lightweight Python web framework that provides flexibility while keeping the application structure simple. It allows developers to include only the components that are necessary for the project.

Advantages:

- Minimal and easy to understand architecture  
- Suitable for rapid development and prototyping  
- Greater control over application structure  
- Well-suited for small to medium-sized applications  

Because Routemate focuses on a clearly defined route and limited feature set, Flask provides sufficient functionality without adding unnecessary complexity.


### Django

Django is a full-featured Python web framework that includes built-in modules such as authentication systems, an administrative interface, and object-relational mapping.

Advantages:

- Strong built-in security features  
- Integrated authentication and admin tools  
- Scalable for larger applications  

Limitations for this project:

- Heavier framework than required for the defined scope  
- Additional complexity for configuration and structure  
- More features than needed for a minimal fixed-route system  


### Backend Decision

Flask is selected as the backend framework because it aligns with the project’s controlled scope and allows for a clean, manageable architecture. Since the primary goal is feasibility validation and structured system design, Flask provides the right balance between flexibility and simplicity.


## Database Evaluation

### SQLite

SQLite is a lightweight, file-based relational database that does not require a separate server process. It integrates easily with Python and is suitable for development and moderate workloads.

Advantages:

- Simple setup with no additional server configuration  
- Minimal overhead  
- Fully sufficient for structured ride data storage  
- Ideal for prototypes and academic projects  


### PostgreSQL

PostgreSQL is a robust, open-source relational database system widely used in production environments.

Advantages:

- High scalability and performance  
- Advanced querying capabilities  
- Strong support for large datasets  

Limitations for this project:

- Requires additional configuration and maintenance  
- Unnecessary complexity for a limited-scope prototype  


### Database Decision

SQLite is selected for the initial development phase of Routemate due to its simplicity and ease of integration. The system design remains compatible with potential migration to PostgreSQL if scalability becomes a future requirement.


## Web Application vs. Mobile Application

Routemate is intentionally designed as a web application rather than a native mobile application. A web-based approach ensures cross-device accessibility without requiring installation or platform-specific development. It also reduces development overhead and aligns better with the time constraints of a semester-long academic project.

From a feasibility perspective, a web application allows faster iteration and easier deployment while still demonstrating core system design and backend functionality.


## Feasibility Analysis

The project is technically feasible within the semester timeline because it focuses on a clearly defined and limited feature set:

- Fixed-route ride listings  
- Basic ride creation and retrieval  
- Structured database modeling  
- Simple matching logic based on route and schedule  

Advanced features such as payment integration, real-time GPS tracking, and large-scale user authentication are intentionally excluded from the initial scope to maintain realistic boundaries.

By restricting the system to a defined commuting corridor and limiting functionality to core ride coordination, the project remains achievable without compromising technical depth.


## Conclusion

The selected technology stack — Flask for backend development and SQLite for data storage — provides a practical and manageable foundation for building Routemate. These technologies support rapid development, clear architectural design, and controlled complexity, making them well-suited for a master’s-level feasibility study and prototype implementation.

Overall, the proposed system is technically realistic within the semester timeline and appropriately scoped for structured academic development.

----------------------------------------------------------------------------------------------------------------------
----------------------------------------------------------------------------------------------------------------------


## Cycle 2 — changing the Stack

In Review Cycle 1, I built a basic prototype of RouteMate using Flask and SQLite. It was enough to prove that the server runs and can connect to a database, but as I start building real features like user accounts and ride management, I need to evaluate whether that stack is the right choice going forward.

### Why Move Away from Flask + SQLite?

- SQLite stores everything in a single file. It works fine for one person testing locally, but it doesn't handle multiple users reading and writing at the same time very well.
- SQLite has no concept of user accounts or passwords at the database level — anyone with access to the file can read everything.
- Flask works, but I've been reading about FastAPI and it seems to offer some things that would help as the project grows — like automatic input validation and built-in API documentation.

### What I'm Evaluating

1. **FastAPI vs Flask** —  How FastAPI handles form submissions, Jinja2 templating, and authentication compared to Flask, since RouteMate is a server-rendered app and not just an API.
2. **MySQL vs SQLite** — Whether MySQL is a better fit for RouteMate as it needs to handle multiple users, store passwords securely, and support proper relational data like users, rides, and bookings.
3. **SQLAlchemy as ORM** — The benefits of using SQLAlchemy to manage database operations instead of writing raw SQL, especially for keeping the code clean and preventing security issues like SQL injection

## Flask vs FastAPI — Comparison

### Flask

- Has been around since 2010, huge community and tons of tutorials available
- Very minimal by default you add extensions for everything (forms, auth, validation)
- Handles Jinja2 templates natively since it's built on top of the Jinja2 project
- No built-in input validation, I'd need something like WTForms to validate form data
- Synchronous by default, which is fine for a small app but could be limiting later

### FastAPI

- Newer framework (released 2018), built on top of Starlette and Pydantic
- Has built-in request validation through Pydantic if I define what a request should look like, FastAPI automatically rejects bad input
- Generates interactive API documentation automatically at `/docs` which is helpful for testing
- Supports async out of the box, which could help if multiple users are booking rides at the same time
- Jinja2 templates are supported but need manual setup it's not as plug-and-play as Flask for server-rendered pages

### Why I'm Going with FastAPI

For RouteMate, the main reasons are:
- Built-in validation saves me from writing a lot of manual checks on form data
- Auto-generated docs make it easier to test and demo the API during reviews
- Async support is a nice safety net as the app grows
- The learning experience is more relevant since FastAPI is widely used in the industry right now

The one tradeoff is that form handling and templates need a bit more setup compared to Flask, but it's manageable.

## MySQL vs SQLite — Comparison

### SQLite

- No setup needed — just a single file, which is why I used it in Cycle 1
- Good for prototyping and testing quickly
- Doesn't handle multiple users writing to the database at the same time well
- No user accounts or password protection at the database level
- Not ideal for a multi-user web application

### MySQL

- Runs as a separate server, which means it can handle multiple connections at once
- Has proper user accounts and access control
- Widely used in production web applications
- Supports full relational features like foreign keys, joins, and indexing
- Needs installation and setup, which adds some complexity

### Why MySQL for RouteMate

RouteMate will have multiple users creating accounts, posting rides, and booking seats — potentially at the same time. SQLite would struggle with that. MySQL handles concurrent access properly and gives me a real database setup that mirrors how the app would work in production. The extra setup is worth it.

## Conclusion

Based on this evaluation, I'm moving forward with **FastAPI + MySQL + SQLAlchemy** for Cycle 2. FastAPI gives better validation and async support, MySQL handles multiple users properly, and SQLAlchemy keeps the database code clean and secure.

--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

## Cycle 3 — PostgreSQL vs MySQL Comparison

I installed PostgreSQL and tested the application on it to validate my decision to use MySQL. Since the app uses SQLAlchemy as the ORM layer, the only change needed was the database connection URL in the `.env` file no Python code had to change at all.

### Setup Experience

- **MySQL:** I had already set it up in Cycle 2 using MySQL Workbench. The process was straightforward. install, set a root password, create the database, and connect. MySQL Workbench made it easy to run queries and check data visually.
- **PostgreSQL:** Downloaded the installer from the official site, set a password during setup, and used `pgAdmin` to create the database. The setup took a bit longer since pgAdmin's interface was new to me and works differently from MySQL Workbench. I also had to install the `psycopg2-binary` Python driver separately, whereas PyMySQL for MySQL is pure Python and didn't need any extra system-level dependencies.

### Running the App

I changed the connection URL in `.env` from MySQL to PostgreSQL:

- MySQL: `mysql+pymysql://root:password@localhost:3306/routemate`
- PostgreSQL: `postgresql+psycopg2://postgres:password@localhost:5432/routemate`

After switching, I started the server and SQLAlchemy automatically created all three tables (users, rides, bookings) in PostgreSQL. I registered a new user, logged in, and posted a ride everything worked exactly the same as it did with MySQL. This confirmed that SQLAlchemy fully abstracts the database layer.

### Differences I Noticed

- PostgreSQL required installing a compiled driver (`psycopg2-binary`) while MySQL worked with a pure Python driver (`pymysql`). This caused a minor compatibility issue with the bcrypt library that needed a version fix.
- pgAdmin felt heavier and more complex compared to MySQL Workbench for basic tasks like running queries and checking table data.
- PostgreSQL is stricter with certain data types and constraints, which can help catch bugs earlier but also adds some friction during development.
- Both databases handled the same SQLAlchemy models and queries without any code changes.

### Why I'm Staying with MySQL

For RouteMate's current scope a commute-sharing prototype with users, rides, and bookings both databases work equally well. I'm sticking with MySQL because:

1. It was already set up and working from Cycle 2, so switching would add complexity without a clear benefit.
2. MySQL Workbench is simpler and quicker for basic development tasks like checking data.
3. The app doesn't need PostgreSQL's advanced features like JSON columns or full-text search.
4. The fact that switching was this easy proves that if the project ever needed PostgreSQL in the future, the migration would be minimal since SQLAlchemy handles the differences.

The main takeaway from this comparison is that choosing an ORM like SQLAlchemy was a good decision. It made the database layer interchangeable with just a one-line config change.