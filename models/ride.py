from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Ride(Base):
    __tablename__ = "rides"

    id = Column(Integer, primary_key=True, autoincrement=True)
    driver_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    direction = Column(String(50), nullable=False)
    ride_date = Column(Date, nullable=False)
    departure_time = Column(Time, nullable=False)
    total_seats = Column(Integer, nullable=False, default=3)
    available_seats = Column(Integer, nullable=False, default=3)
    pickup_note = Column(String(255), nullable=True)
    dropoff_note = Column(String(255), nullable=True)
    price_per_seat = Column(Integer, default=0)
    status = Column(String(20), default="active")
    created_at = Column(DateTime, server_default=func.now())

    # Relationships
    driver = relationship("User", back_populates="rides_offered")
    bookings = relationship("Booking", back_populates="ride")
    