from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Rates(BaseModel):
    lot_id: Optional[int]=None
    rate_name: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[float]=None
    duration_unit: Optional[str]=None
    is_active: Optional[int]=None


class ReadRates(BaseModel):
    lot_id: Optional[int]=None
    rate_name: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[float]=None
    duration_unit: Optional[str]=None
    is_active: Optional[int]=None
    class Config:
        from_attributes = True


class ParkingSpots(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_reserved: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadParkingSpots(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_reserved: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    rate_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    calculated_duration_minutes: Optional[int]=None
    total_fee: Optional[float]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    rate_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    calculated_duration_minutes: Optional[int]=None
    total_fee: Optional[float]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_time: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadPayments(BaseModel):
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[float]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_time: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRates(BaseModel):
    lot_id: Optional[int]=None
    rate_name: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[Any]=None
    duration_unit: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PutRatesId(BaseModel):
    id: Optional[int]=None
    lot_id: Optional[int]=None
    rate_name: Optional[str]=None
    rate_type: Optional[str]=None
    price: Optional[Any]=None
    duration_unit: Optional[str]=None
    is_active: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    phone_number: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    user_id: Optional[int]=None
    license_plate: Optional[str]=None
    make: Optional[str]=None
    model: Optional[str]=None
    color: Optional[str]=None
    registration_expiry: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSessions(BaseModel):
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    rate_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    calculated_duration_minutes: Optional[int]=None
    total_fee: Optional[Any]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpots(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_reserved: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSpotsId(BaseModel):
    id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    spot_type: Optional[str]=None
    is_reserved: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_time: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: Optional[int]=None
    session_id: Optional[int]=None
    user_id: Optional[int]=None
    amount: Optional[Any]=None
    payment_method: Optional[str]=None
    transaction_id: Optional[str]=None
    payment_time: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingSessionsId(BaseModel):
    id: Optional[int]=None
    vehicle_id: Optional[int]=None
    spot_id: Optional[int]=None
    rate_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None
    calculated_duration_minutes: Optional[int]=None
    total_fee: Optional[Any]=None
    status: Optional[str]=None
    payment_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingLots(BaseModel):
    name: Optional[str]=None
    address: Optional[str]=None
    total_capacity: Optional[int]=None
    current_occupancy: Optional[int]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for get_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRatesIdQueryParams(BaseModel):
    """Query parameter validation for get_rates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_rates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingLotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_lots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteVehiclesIdQueryParams(BaseModel):
    """Query parameter validation for delete_vehicles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteParkingSpotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_parking_spots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetParkingSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_parking_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
