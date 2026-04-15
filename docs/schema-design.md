# Ride and Booking Schema Design

## Background

RouteMate currently has a Users table that stores account info for both drivers and riders. To make the app actually useful, I need two more tables, one for rides that drivers post, and one for bookings when riders reserve a seat. Before writing any code, I want to plan out how these tables should look and how they connect to each other.

## What Needs to Be Stored

### Rides
A ride is posted by a driver. It needs to capture:
- Which user posted it (the driver)
- Direction — Manchester to Durham or Durham to Manchester
- Date and departure time
- How many seats are available
- Optional pickup and dropoff notes
- Optional price per seat
- Status — is the ride active, full, cancelled, or completed?

### Bookings
A booking is when a rider reserves a seat on a ride. It needs to capture:
- Which ride it's for
- Which user booked it (the rider)
- How many seats they booked
- Status — confirmed or cancelled
- Optional note to the driver

## Table Relationships

### How the tables connect

- **User → Rides:** One user (driver) can post many rides. This is a one-to-many relationship. Each ride has a `driver_id` column that points back to the user who created it.
- **User → Bookings:** One user (rider) can make many bookings. Also one-to-many. Each booking has a `rider_id` column pointing to the user who booked it.
- **Ride → Bookings:** One ride can have many bookings. Each booking has a `ride_id` column pointing to which ride it's for.

So a Booking sits in the middle — it connects a rider to a ride. And a ride connects back to the driver who posted it.

### Foreign Keys

- `rides.driver_id` → references `users.id`
- `bookings.ride_id` → references `rides.id`
- `bookings.rider_id` → references `users.id`

### What happens when something gets deleted?

If a driver cancels a ride, all the bookings for that ride should also get cancelled. SQLAlchemy handles this with cascade delete — when a ride is removed, it automatically removes the connected bookings too. Same idea if a user account gets deleted — their rides and bookings should go with it.

### Seat Count Logic

When a rider books a seat:
1. Check if the ride has enough available seats
2. Create the booking record
3. Reduce `available_seats` on the ride
4. If `available_seats` hits 0, change the ride status to "full"

When a rider cancels:
1. Mark the booking as cancelled
2. Add the seats back to `available_seats`
3. If the ride was "full", change it back to "active"

## SQLAlchemy Implementation Plan

In SQLAlchemy, these relationships are set up using `ForeignKey` for the column-level link and `relationship()` for the Python-level access. For example, if I have a Ride object, I can access `ride.driver` to get the user who posted it, and `ride.bookings` to get all the bookings for that ride. This works the other way too from a User object I can access `user.rides_offered` to get all rides they posted.

I'll also use `back_populates` to make the relationship work in both directions. So when I define the relationship on the Ride model pointing to User, I also define one on User pointing back to Ride. SQLAlchemy keeps them in sync automatically.

For cascade deletes, I'll add `cascade="all, delete-orphan"` to the relationship definition. This tells SQLAlchemy that if a ride gets deleted, all its bookings should be deleted too.

## Summary

The database will have three tables users, rides, and bookings. Users connect to rides through `driver_id`, and bookings sit in the middle connecting a rider to a ride. The seat count logic will be handled in the application code when creating or cancelling bookings. This schema should cover everything RouteMate needs for the core ride-sharing functionality.