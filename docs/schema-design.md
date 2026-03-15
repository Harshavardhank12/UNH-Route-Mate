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
