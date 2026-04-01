from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ride_id = Column(Integer, ForeignKey("rides.id"), nullable=False)
    rider_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    seats_booked = Column(Integer, default=1, nullable=False)
    status = Column(String(20), default="confirmed")
    note = Column(String(255), nullable=True)
    created_at = Column(DateTime, server_default=func.now())

    ride = relationship("Ride", back_populates="bookings")
    rider = relationship("User", back_populates="bookings")