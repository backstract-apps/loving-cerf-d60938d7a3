from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    phone_number = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Vehicles(Base):
    __tablename__ = 'vehicles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    license_plate = Column(String, primary_key=False )
    make = Column(String, primary_key=False )
    model = Column(String, primary_key=False )
    color = Column(String, primary_key=False )
    registration_expiry = Column(Date, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingLots(Base):
    __tablename__ = 'parking_lots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    address = Column(String, primary_key=False )
    total_capacity = Column(Integer, primary_key=False )
    current_occupancy = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Rates(Base):
    __tablename__ = 'rates'
    id = Column(Integer, primary_key=True, autoincrement=True )
    lot_id = Column(Integer, primary_key=False )
    rate_name = Column(String, primary_key=False )
    rate_type = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    duration_unit = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )


class ParkingSpots(Base):
    __tablename__ = 'parking_spots'
    id = Column(Integer, primary_key=True, autoincrement=True )
    parking_lot_id = Column(Integer, primary_key=False )
    spot_number = Column(String, primary_key=False )
    spot_type = Column(String, primary_key=False )
    is_reserved = Column(Integer, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ParkingSessions(Base):
    __tablename__ = 'parking_sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    vehicle_id = Column(Integer, primary_key=False )
    spot_id = Column(Integer, primary_key=False )
    rate_id = Column(Integer, primary_key=False )
    entry_time = Column(DateTime, primary_key=False )
    exit_time = Column(DateTime, primary_key=False )
    calculated_duration_minutes = Column(Integer, primary_key=False )
    total_fee = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    payment_status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Payments(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    session_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    payment_method = Column(String, primary_key=False )
    transaction_id = Column(String, primary_key=False )
    payment_time = Column(DateTime, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


