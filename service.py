from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_one": vehicles_one},
    }
    return res


async def get_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_one": parking_lots_one},
    }
    return res


async def get_rates_id(db: Session, id: int):

    query = db.query(models.Rates)
    query = query.filter(and_(models.Rates.id == id))

    rates_one = query.first()

    rates_one = (
        (rates_one.to_dict() if hasattr(rates_one, "to_dict") else vars(rates_one))
        if rates_one
        else rates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_one": rates_one},
    }
    return res


async def post_rates(db: Session, raw_data: schemas.PostRates):
    lot_id: int = raw_data.lot_id
    rate_name: str = raw_data.rate_name
    rate_type: str = raw_data.rate_type
    price: float = raw_data.price
    duration_unit: str = raw_data.duration_unit
    is_active: int = raw_data.is_active

    record_to_be_added = {
        "price": price,
        "lot_id": lot_id,
        "is_active": is_active,
        "rate_name": rate_name,
        "rate_type": rate_type,
        "duration_unit": duration_unit,
    }
    new_rates = models.Rates(**record_to_be_added)
    db.add(new_rates)
    db.commit()
    db.refresh(new_rates)
    rates_inserted_record = new_rates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_inserted_record": rates_inserted_record},
    }
    return res


async def put_rates_id(db: Session, raw_data: schemas.PutRatesId):
    id: int = raw_data.id
    lot_id: int = raw_data.lot_id
    rate_name: str = raw_data.rate_name
    rate_type: str = raw_data.rate_type
    price: float = raw_data.price
    duration_unit: str = raw_data.duration_unit
    is_active: int = raw_data.is_active

    query = db.query(models.Rates)
    query = query.filter(and_(models.Rates.id == id))
    rates_edited_record = query.first()

    if rates_edited_record:
        for key, value in {
            "id": id,
            "price": price,
            "lot_id": lot_id,
            "is_active": is_active,
            "rate_name": rate_name,
            "rate_type": rate_type,
            "duration_unit": duration_unit,
        }.items():
            setattr(rates_edited_record, key, value)

        db.commit()
        db.refresh(rates_edited_record)

        rates_edited_record = (
            rates_edited_record.to_dict()
            if hasattr(rates_edited_record, "to_dict")
            else vars(rates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_edited_record": rates_edited_record},
    }
    return res


async def delete_rates_id(db: Session, id: int):

    query = db.query(models.Rates)
    query = query.filter(and_(models.Rates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        rates_deleted = record_to_delete.to_dict()
    else:
        rates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_deleted": rates_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    phone_number: str = raw_data.phone_number
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "username": username,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "phone_number": phone_number,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    phone_number: str = raw_data.phone_number
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "username": username,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "phone_number": phone_number,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_parking_lots(db: Session):

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_all": parking_lots_all},
    }
    return res


async def put_parking_lots_id(db: Session, raw_data: schemas.PutParkingLotsId):
    id: int = raw_data.id
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: int = raw_data.total_capacity
    current_occupancy: int = raw_data.current_occupancy
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "address": address,
            "created_at": created_at,
            "total_capacity": total_capacity,
            "current_occupancy": current_occupancy,
        }.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_edited_record": parking_lots_edited_record},
    }
    return res


async def delete_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_deleted": parking_lots_deleted},
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_all": vehicles_all},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    registration_expiry: datetime.date = convert_to_datetime(
        raw_data.registration_expiry
    )
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "make": make,
        "color": color,
        "model": model,
        "user_id": user_id,
        "created_at": created_at,
        "license_plate": license_plate,
        "registration_expiry": registration_expiry,
    }
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_inserted_record": vehicles_inserted_record},
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    license_plate: str = raw_data.license_plate
    make: str = raw_data.make
    model: str = raw_data.model
    color: str = raw_data.color
    registration_expiry: datetime.date = convert_to_datetime(
        raw_data.registration_expiry
    )
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "make": make,
            "color": color,
            "model": model,
            "user_id": user_id,
            "created_at": created_at,
            "license_plate": license_plate,
            "registration_expiry": registration_expiry,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_edited_record": vehicles_edited_record},
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"vehicles_deleted": vehicles_deleted},
    }
    return res


async def post_parking_sessions(db: Session, raw_data: schemas.PostParkingSessions):
    vehicle_id: int = raw_data.vehicle_id
    spot_id: int = raw_data.spot_id
    rate_id: int = raw_data.rate_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    calculated_duration_minutes: int = raw_data.calculated_duration_minutes
    total_fee: float = raw_data.total_fee
    status: str = raw_data.status
    payment_status: str = raw_data.payment_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "rate_id": rate_id,
        "spot_id": spot_id,
        "exit_time": exit_time,
        "total_fee": total_fee,
        "created_at": created_at,
        "entry_time": entry_time,
        "vehicle_id": vehicle_id,
        "payment_status": payment_status,
        "calculated_duration_minutes": calculated_duration_minutes,
    }
    new_parking_sessions = models.ParkingSessions(**record_to_be_added)
    db.add(new_parking_sessions)
    db.commit()
    db.refresh(new_parking_sessions)
    parking_sessions_inserted_record = new_parking_sessions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_inserted_record": parking_sessions_inserted_record},
    }
    return res


async def delete_parking_sessions_id(db: Session, id: int):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_sessions_deleted = record_to_delete.to_dict()
    else:
        parking_sessions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_deleted": parking_sessions_deleted},
    }
    return res


async def get_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    parking_spots_one = query.first()

    parking_spots_one = (
        (
            parking_spots_one.to_dict()
            if hasattr(parking_spots_one, "to_dict")
            else vars(parking_spots_one)
        )
        if parking_spots_one
        else parking_spots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_one": parking_spots_one},
    }
    return res


async def post_parking_spots(db: Session, raw_data: schemas.PostParkingSpots):
    parking_lot_id: int = raw_data.parking_lot_id
    spot_number: str = raw_data.spot_number
    spot_type: str = raw_data.spot_type
    is_reserved: int = raw_data.is_reserved
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "spot_type": spot_type,
        "created_at": created_at,
        "is_reserved": is_reserved,
        "spot_number": spot_number,
        "parking_lot_id": parking_lot_id,
    }
    new_parking_spots = models.ParkingSpots(**record_to_be_added)
    db.add(new_parking_spots)
    db.commit()
    db.refresh(new_parking_spots)
    parking_spots_inserted_record = new_parking_spots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_inserted_record": parking_spots_inserted_record},
    }
    return res


async def put_parking_spots_id(db: Session, raw_data: schemas.PutParkingSpotsId):
    id: int = raw_data.id
    parking_lot_id: int = raw_data.parking_lot_id
    spot_number: str = raw_data.spot_number
    spot_type: str = raw_data.spot_type
    is_reserved: int = raw_data.is_reserved
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))
    parking_spots_edited_record = query.first()

    if parking_spots_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "spot_type": spot_type,
            "created_at": created_at,
            "is_reserved": is_reserved,
            "spot_number": spot_number,
            "parking_lot_id": parking_lot_id,
        }.items():
            setattr(parking_spots_edited_record, key, value)

        db.commit()
        db.refresh(parking_spots_edited_record)

        parking_spots_edited_record = (
            parking_spots_edited_record.to_dict()
            if hasattr(parking_spots_edited_record, "to_dict")
            else vars(parking_spots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_edited_record": parking_spots_edited_record},
    }
    return res


async def delete_parking_spots_id(db: Session, id: int):

    query = db.query(models.ParkingSpots)
    query = query.filter(and_(models.ParkingSpots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spots_deleted = record_to_delete.to_dict()
    else:
        parking_spots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_deleted": parking_spots_deleted},
    }
    return res


async def get_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(db: Session, raw_data: schemas.PostPayments):
    session_id: int = raw_data.session_id
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    transaction_id: str = raw_data.transaction_id
    payment_time: str = convert_to_datetime(raw_data.payment_time)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "amount": amount,
        "status": status,
        "user_id": user_id,
        "created_at": created_at,
        "session_id": session_id,
        "payment_time": payment_time,
        "payment_method": payment_method,
        "transaction_id": transaction_id,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(db: Session, raw_data: schemas.PutPaymentsId):
    id: int = raw_data.id
    session_id: int = raw_data.session_id
    user_id: int = raw_data.user_id
    amount: float = raw_data.amount
    payment_method: str = raw_data.payment_method
    transaction_id: str = raw_data.transaction_id
    payment_time: str = convert_to_datetime(raw_data.payment_time)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "amount": amount,
            "status": status,
            "user_id": user_id,
            "created_at": created_at,
            "session_id": session_id,
            "payment_time": payment_time,
            "payment_method": payment_method,
            "transaction_id": transaction_id,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()
        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def get_rates(db: Session):

    query = db.query(models.Rates)

    rates_all = query.all()
    rates_all = (
        [new_data.to_dict() for new_data in rates_all] if rates_all else rates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"rates_all": rates_all},
    }
    return res


async def get_parking_sessions(db: Session):

    query = db.query(models.ParkingSessions)

    parking_sessions_all = query.all()
    parking_sessions_all = (
        [new_data.to_dict() for new_data in parking_sessions_all]
        if parking_sessions_all
        else parking_sessions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_all": parking_sessions_all},
    }
    return res


async def get_parking_sessions_id(db: Session, id: int):

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))

    parking_sessions_one = query.first()

    parking_sessions_one = (
        (
            parking_sessions_one.to_dict()
            if hasattr(parking_sessions_one, "to_dict")
            else vars(parking_sessions_one)
        )
        if parking_sessions_one
        else parking_sessions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_one": parking_sessions_one},
    }
    return res


async def put_parking_sessions_id(db: Session, raw_data: schemas.PutParkingSessionsId):
    id: int = raw_data.id
    vehicle_id: int = raw_data.vehicle_id
    spot_id: int = raw_data.spot_id
    rate_id: int = raw_data.rate_id
    entry_time: str = convert_to_datetime(raw_data.entry_time)
    exit_time: str = convert_to_datetime(raw_data.exit_time)
    calculated_duration_minutes: int = raw_data.calculated_duration_minutes
    total_fee: float = raw_data.total_fee
    status: str = raw_data.status
    payment_status: str = raw_data.payment_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ParkingSessions)
    query = query.filter(and_(models.ParkingSessions.id == id))
    parking_sessions_edited_record = query.first()

    if parking_sessions_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "rate_id": rate_id,
            "spot_id": spot_id,
            "exit_time": exit_time,
            "total_fee": total_fee,
            "created_at": created_at,
            "entry_time": entry_time,
            "vehicle_id": vehicle_id,
            "payment_status": payment_status,
            "calculated_duration_minutes": calculated_duration_minutes,
        }.items():
            setattr(parking_sessions_edited_record, key, value)

        db.commit()
        db.refresh(parking_sessions_edited_record)

        parking_sessions_edited_record = (
            parking_sessions_edited_record.to_dict()
            if hasattr(parking_sessions_edited_record, "to_dict")
            else vars(parking_sessions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_sessions_edited_record": parking_sessions_edited_record},
    }
    return res


async def get_parking_spots(db: Session):

    query = db.query(models.ParkingSpots)

    parking_spots_all = query.all()
    parking_spots_all = (
        [new_data.to_dict() for new_data in parking_spots_all]
        if parking_spots_all
        else parking_spots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_spots_all": parking_spots_all},
    }
    return res


async def get_payments(db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    name: str = raw_data.name
    address: str = raw_data.address
    total_capacity: int = raw_data.total_capacity
    current_occupancy: int = raw_data.current_occupancy
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "address": address,
        "created_at": created_at,
        "total_capacity": total_capacity,
        "current_occupancy": current_occupancy,
    }
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"parking_lots_inserted_record": parking_lots_inserted_record},
    }
    return res
