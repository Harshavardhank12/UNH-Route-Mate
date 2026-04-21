from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from database import SessionLocal, init_db
from models.user import User
from models.ride import Ride
from models.booking import Booking
from datetime import datetime, date
from utils.auth import hash_password, verify_password, create_access_token, decode_access_token
from typing import Optional

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


# Create tables on startup
@app.on_event("startup")
def on_startup():
    init_db()


# Database dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Get logged-in user from cookie
def get_current_user(request: Request, db: Session = Depends(get_db)) -> Optional[User]:
    token = request.cookies.get("access_token")
    if not token:
        return None
    payload = decode_access_token(token)
    if not payload:
        return None
    user = db.query(User).filter(User.id == int(payload.get("sub"))).first()
    return user


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.get("/register", response_class=HTMLResponse)
def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})


@app.get("/login", response_class=HTMLResponse)
def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.post("/register")
def register(
    full_name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(""),
    password: str = Form(...),
    is_driver: Optional[str] = Form(None),
    car_model: str = Form(""),
    car_color: str = Form(""),
    license_plate: str = Form(""),
    db: Session = Depends(get_db),
):
    # Check if email already exists
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        return templates.TemplateResponse("register.html", {
            "request": {},
            "error": "Email already registered"
        })

    user = User(
        full_name=full_name,
        email=email,
        phone=phone or None,
        hashed_password=hash_password(password),
        is_driver=is_driver == "on",
        car_model=car_model or None,
        car_color=car_color or None,
        license_plate=license_plate or None,
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    # Auto-login after registration
    token = create_access_token({"sub": str(user.id)})
    response = RedirectResponse(url="/dashboard", status_code=303)
    response.set_cookie(key="access_token", value=token, httponly=True)
    return response


@app.post("/login")
def login(
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        return templates.TemplateResponse("login.html", {
            "request": {},
            "error": "Invalid email or password"
        })

    token = create_access_token({"sub": str(user.id)})
    response = RedirectResponse(url="/dashboard", status_code=303)
    response.set_cookie(key="access_token", value=token, httponly=True)
    return response


@app.get("/logout")
def logout():
    response = RedirectResponse(url="/", status_code=303)
    response.delete_cookie("access_token")
    return response


@app.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")
    my_rides = []
    if user.is_driver:
        my_rides = db.query(Ride).filter(
            Ride.driver_id == user.id,
            Ride.status == "active"
        ).order_by(Ride.ride_date).all()

    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "user": user,
        "my_rides": my_rides,
    })

@app.get("/post-ride", response_class=HTMLResponse)
def post_ride_page(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user or not user.is_driver:
        return RedirectResponse(url="/dashboard")
    return templates.TemplateResponse("post_ride.html", {"request": request, "user": user})


@app.post("/post-ride")
def create_ride(
    direction: str = Form(...),
    ride_date: str = Form(...),
    departure_time: str = Form(...),
    total_seats: int = Form(3),
    pickup_note: str = Form(""),
    dropoff_note: str = Form(""),
    price_per_seat: float = Form(0),
    request: Request = None,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user or not user.is_driver:
        return RedirectResponse(url="/dashboard")

    ride = Ride(
        driver_id=user.id,
        direction=direction,
        ride_date=datetime.strptime(ride_date, "%Y-%m-%d").date(),
        departure_time=datetime.strptime(departure_time, "%H:%M").time(),
        total_seats=total_seats,
        available_seats=total_seats,
        pickup_note=pickup_note or None,
        dropoff_note=dropoff_note or None,
        price_per_seat=int(price_per_seat * 100),
        status="active",
    )
    db.add(ride)
    db.commit()
    return RedirectResponse(url="/dashboard", status_code=303)


@app.get("/browse", response_class=HTMLResponse)
def browse_rides(
    request: Request,
    direction: str = "all",
    ride_date: str = "",
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")

    today = date.today()
    query = db.query(Ride).filter(Ride.ride_date >= today, Ride.status == "ACTIVE")

    if direction and direction != "all":
        query = query.filter(Ride.direction == direction)
    if ride_date:
        query = query.filter(Ride.ride_date == date.fromisoformat(ride_date))

    rides = query.order_by(Ride.ride_date, Ride.departure_time).all()

    # Add driver name to each ride
    rides_with_info = []
    for ride in rides:
        driver = db.query(User).filter(User.id == ride.driver_id).first()
        rides_with_info.append({
            "id": ride.id,
            "driver_id": ride.driver_id,
            "driver_name": driver.full_name if driver else "Unknown",
            "direction": ride.direction,
            "ride_date": ride.ride_date,
            "departure_time": ride.departure_time,
            "available_seats": ride.available_seats,
            "pickup_note": ride.pickup_note,
            "dropoff_note": ride.dropoff_note,
            "price_per_seat": ride.price_per_seat,
            "status": ride.status,
        })

    return templates.TemplateResponse("browse_rides.html", {
        "request": request,
        "user": user,
        "rides": rides_with_info,
        "filter_direction": direction,
        "filter_date": ride_date,
    })


@app.post("/book-ride")
def book_ride(
    ride_id: int = Form(...),
    request: Request = None,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")

    ride = db.query(Ride).filter(Ride.id == ride_id).first()
    if not ride or ride.status.upper() != "ACTIVE" or ride.available_seats < 1:
        return RedirectResponse(url="/browse", status_code=303)

    # Can't book your own ride
    if ride.driver_id == user.id:
        return RedirectResponse(url="/browse", status_code=303)

    # Check if already booked
    existing = db.query(Booking).filter(
        Booking.ride_id == ride_id,
        Booking.rider_id == user.id,
        Booking.status == "confirmed"
    ).first()
    if existing:
        return RedirectResponse(url="/browse", status_code=303)

    # Create booking
    booking = Booking(
        ride_id=ride_id,
        rider_id=user.id,
        seats_booked=1,
        status="confirmed",
    )
    ride.available_seats -= 1
    if ride.available_seats <= 0:
        ride.status = "full"

    db.add(booking)
    db.commit()
    return RedirectResponse(url="/my-bookings", status_code=303)


@app.post("/cancel-booking")
def cancel_booking(
    booking_id: int = Form(...),
    request: Request = None,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")

    booking = db.query(Booking).filter(
        Booking.id == booking_id,
        Booking.rider_id == user.id
    ).first()
    if not booking:
        return RedirectResponse(url="/my-bookings", status_code=303)

    booking.status = "cancelled"

    # Restore seat on ride
    ride = db.query(Ride).filter(Ride.id == booking.ride_id).first()
    if ride:
        ride.available_seats += 1
        if ride.status == "full":
            ride.status = "active"

    db.commit()
    return RedirectResponse(url="/my-bookings", status_code=303)


@app.get("/my-bookings", response_class=HTMLResponse)
def my_bookings(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")

    bookings = db.query(Booking).filter(Booking.rider_id == user.id).order_by(Booking.created_at.desc()).all()

    bookings_with_info = []
    for booking in bookings:
        ride = db.query(Ride).filter(Ride.id == booking.ride_id).first()
        driver = db.query(User).filter(User.id == ride.driver_id).first() if ride else None
        bookings_with_info.append({
            "id": booking.id,
            "ride_date": ride.ride_date if ride else None,
            "departure_time": ride.departure_time if ride else None,
            "direction": ride.direction if ride else None,
            "driver_name": driver.full_name if driver else "Unknown",
            "seats_booked": booking.seats_booked,
            "status": booking.status,
        })

    return templates.TemplateResponse("my_bookings.html", {
        "request": request,
        "user": user,
        "bookings": bookings_with_info,
    })


@app.get("/my-rides", response_class=HTMLResponse)
def my_rides(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user or not user.is_driver:
        return RedirectResponse(url="/dashboard")

    rides = db.query(Ride).filter(
        Ride.driver_id == user.id
    ).order_by(Ride.ride_date.desc()).all()

    rides_with_info = []
    for ride in rides:
        bookings = db.query(Booking).filter(
            Booking.ride_id == ride.id,
            Booking.status.in_(["confirmed", "CONFIRMED"])
        ).all()

        passengers = []
        for booking in bookings:
            rider = db.query(User).filter(User.id == booking.rider_id).first()
            if rider:
                passengers.append({
                    "name": rider.full_name,
                    "phone": rider.phone,
                    "seats": booking.seats_booked,
                })

        rides_with_info.append({
            "id": ride.id,
            "direction": ride.direction,
            "ride_date": ride.ride_date,
            "departure_time": ride.departure_time,
            "total_seats": ride.total_seats,
            "available_seats": ride.available_seats,
            "pickup_note": ride.pickup_note,
            "dropoff_note": ride.dropoff_note,
            "status": ride.status,
            "passengers": passengers,
        })

    return templates.TemplateResponse("my_rides.html", {
        "request": request,
        "user": user,
        "rides": rides_with_info,
    })


@app.post("/cancel-ride")
def cancel_ride(
    ride_id: int = Form(...),
    request: Request = None,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")

    ride = db.query(Ride).filter(
        Ride.id == ride_id,
        Ride.driver_id == user.id
    ).first()
    if not ride:
        return RedirectResponse(url="/my-rides", status_code=303)

    ride.status = "CANCELLED"

    # Cancel all bookings for this ride
    db.query(Booking).filter(
        Booking.ride_id == ride_id,
        Booking.status.in_(["confirmed", "CONFIRMED"])
    ).update({"status": "CANCELLED"}, synchronize_session="fetch")

    db.commit()
    return RedirectResponse(url="/my-rides", status_code=303)


@app.get("/profile", response_class=HTMLResponse)
def profile_page(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")
    return templates.TemplateResponse("profile.html", {"request": request, "user": user})


@app.post("/profile")
def update_profile(
    full_name: str = Form(...),
    phone: str = Form(""),
    is_driver: Optional[str] = Form(None),
    car_model: str = Form(""),
    car_color: str = Form(""),
    license_plate: str = Form(""),
    request: Request = None,
    db: Session = Depends(get_db),
):
    user = get_current_user(request, db)
    if not user:
        return RedirectResponse(url="/login")

    user.full_name = full_name
    user.phone = phone or None
    user.is_driver = is_driver == "on"
    user.car_model = car_model or None
    user.car_color = car_color or None
    user.license_plate = license_plate or None
    db.commit()
    return RedirectResponse(url="/profile", status_code=303)
