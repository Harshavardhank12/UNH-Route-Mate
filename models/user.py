from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    full_name = Column(String(120), nullable=False)
    email = Column(String(180), unique=True, nullable=False)
    phone = Column(String(20), nullable=True)
    hashed_password = Column(String(255), nullable=False)
    is_driver = Column(Boolean, default=False)
    car_model = Column(String(100), nullable=True)
    car_color = Column(String(50), nullable=True)
    license_plate = Column(String(20), nullable=True)
    created_at = Column(DateTime, server_default=func.now())

    rides_offered = relationship("Ride", back_populates="driver")
    bookings = relationship("Booking", back_populates="rider")