from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class ParkingLots(BaseModel):
    lot_name: str
    total_slots: int
    available_slots: int
    location: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None


class ReadParkingLots(BaseModel):
    lot_name: str
    total_slots: int
    available_slots: int
    location: Optional[str]=None
    created_at: Optional[datetime.time]=None
    updated_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class ParkingRecords(BaseModel):
    lot_id: int
    vehicle_id: int
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    slot_number: int
    status: Optional[Any]=None


class ReadParkingRecords(BaseModel):
    lot_id: int
    vehicle_id: int
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    slot_number: int
    status: Optional[Any]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    vehicle_number: str
    owner_name: str
    vehicle_type: Any
    contact_number: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadVehicles(BaseModel):
    vehicle_number: str
    owner_name: str
    vehicle_type: Any
    contact_number: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    username: str
    password: str
    role: Optional[Any]=None
    created_at: Optional[datetime.time]=None


class ReadUsers(BaseModel):
    username: str
    password: str
    role: Optional[Any]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PostCache(BaseModel):
    cache1: str = Field(..., max_length=100)
    cache2: str = Field(..., max_length=100)

    class Config:
        from_attributes = True

