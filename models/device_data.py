# models/device_data.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class DeviceDataCreate(BaseModel):
    device_id: int = Field(...)
    battery_level: float = Field(...)
    first_sensor_temperature: float = Field(...)
    route_from: str = Field(...)
    route_to: str = Field(...)
    timestamp: Optional[datetime] = None
