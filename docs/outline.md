# Project Outline: Routemate

## 1. Introduction

The goal of this project is to design and build a web-based commute-sharing platform called Routemate for people who travel regularly between Manchester and Durham, New Hampshire. Many students at the University of New Hampshire live in Manchester but work or attend classes at the Durham campus, and currently the main options for getting there are either driving your own car or using ride-hailing services like Uber or Lyft. The problem with ride-hailing is that it gets expensive fast, especially when you're making the same trip two or three times a week on a student budget. Public transit options like Wildcat Transit are limited and don't serve the Manchester area well.

Routemate investigates whether a structured, schedule-based ride-sharing system can offer a more reliable and affordable alternative. Instead of matching strangers in real-time like Uber does, the idea is simple people who are already driving between Manchester and Durham post their ride timings, and others who need a ride can browse and book a seat. The project explores how to build this kind of system from scratch as a web application, covering everything from user accounts and authentication to ride posting and seat booking.


## 2. Objectives

The first objective is to design a clean system architecture that separates the backend logic, database, and frontend into organized layers that are easy to build on over time. This includes defining the database schema to support users, rides, and bookings, and setting up the backend framework to handle form submissions and page rendering.

The second objective is to implement the core features that make the platform usable user registration and login with secure password handling, the ability for drivers to post rides with date, time, direction, and available seats, and the ability for riders to browse available rides and book a seat. These features together form the minimum needed to demonstrate that the concept works.

The third objective is to evaluate whether this system actually addresses the problems it set out to solve. Specifically, does it provide a practical way for regular commuters to coordinate rides without relying on expensive or unreliable alternatives? This evaluation will be based on whether the system functions correctly and whether the design decisions hold up under the project's requirements.

## 3. Approach

The project started with a basic prototype built using Flask and SQLite in Review Cycle 1, which was enough to confirm that the server could run and connect to a database. After working with that prototype, I found some limitations SQLite doesn't handle multiple users well and Flask requires a lot of manual setup for things like input validation and authentication. Based on that experience, I decided to migrate to FastAPI for the backend, MySQL for the database, and SQLAlchemy as the ORM layer. FastAPI provides built-in request validation and async support, MySQL handles concurrent connections properly, and SQLAlchemy lets me work with the database using Python classes instead of writing raw SQL. The frontend uses Jinja2 templates rendered server-side with HTML, CSS, and JavaScript.To validate the choice of MySQL, I also installed and tested the application on PostgreSQL, comparing the setup experience, compatibility, and developer workflow before finalizing the decision.

The first phase covered planning, initial prototyping, and technology selection. The current phase focuses on setting up the new stack, building user authentication, and creating the landing page with signup and login functionality. The next phases will cover ride posting and browsing, seat booking, a user dashboard, and finally testing and refinement. Each phase builds on the previous one, and the project outline will be updated as things evolve.

The tools being used are Python, FastAPI, MySQL, SQLAlchemy, Jinja2, and standard web technologies (HTML, CSS, JavaScript). GitHub is used for version control, issue tracking, and the branching workflow required for each review cycle.

## 4. Expected Results

The main result of this project will be a working web application where drivers can post rides between Manchester and Durham with details like date, time, direction, and available seats, and riders can browse those rides and book a seat. The system will include user registration and login with secure password hashing and session management, so each user has their own account and can manage their rides or bookings.

Beyond the application itself, the project will produce documentation of the design decisions made along the way — including why the tech stack was changed from Flask + SQLite to FastAPI + MySQL, how the database schema was structured, and how authentication was implemented. The goal is not a production-ready app but a functional prototype that clearly demonstrates the core concept of schedule-based commute sharing and shows that the system design is sound.


## 5. Evaluation

The project will be evaluated primarily through functional testing verifying that each feature works as intended. This includes testing that users can register and log in, that drivers can post rides, that riders can browse and book seats, and that seat counts update correctly when bookings are made or cancelled. Each feature will be tested manually by walking through the user flow and checking that the database reflects the correct state after each action.

Beyond functional correctness, the project will be evaluated against its original objectives. Does the system provide a practical way for commuters to coordinate rides? Is the architecture clean and maintainable? Are the design decisions justified and documented? The evaluation focuses on system correctness, logical design, and alignment with the project goals rather than scalability or performance benchmarking, since the scope is a working prototype and not a deployed production system.
