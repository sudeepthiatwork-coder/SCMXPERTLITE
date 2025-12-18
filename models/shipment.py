# models/shipment.py
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ShipmentCreate(BaseModel):
    shipment_no: str = Field(...)
    from_location: str = Field(..., alias="from_location")
    to_location: str = Field(..., alias="to_location")
    device_id: Optional[int] = None
    po_number: Optional[str] = None
    ndc_number: Optional[str] = None
    serial_number: Optional[str] = None
    container_number: Optional[str] = None
    goods_type: Optional[str] = None
    expected_delivery_date: Optional[datetime] = None
    delivery_number: Optional[str] = None
    batch_id: Optional[str] = None
    shipment_description: Optional[str] = None

class ShipmentUpdate(BaseModel):
    status: Optional[str] = None
