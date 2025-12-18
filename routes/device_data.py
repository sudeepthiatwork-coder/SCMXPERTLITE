
# routes/device_data.py

from datetime import datetime
from dotenv import load_dotenv
from fastapi import APIRouter
from pymongo import DESCENDING

from models.device_data import DeviceDataCreate
from db import db

load_dotenv()

router = APIRouter(prefix="/device-data", tags=["Device Data"])

@router.post("/")
async def create_device_data(payload: DeviceDataCreate):
    doc_fn = getattr(payload, "model_dump", None)
    doc = doc_fn() if callable(doc_fn) else payload.dict()

    doc["timestamp"] = doc.get("timestamp") or datetime.utcnow()
    doc["created_at"] = datetime.utcnow()

    await db["device_data"].insert_one(doc)
    return {"message": "Device data stored"}

@router.get("/latest")
async def get_latest(limit: int = 10):
    docs = await db["device_data"].find().sort("created_at", DESCENDING).to_list(limit)
    for d in docs:
        d["id"] = str(d["_id"])
        d.pop("_id", None)
    return docs

@router.get("/by-device/{device_id}")
async def by_device(device_id: int):
    docs = (
        await db["device_data"]
        .find({"device_id": device_id})
        .sort("created_at", DESCENDING)
        .to_list(100)
    )
    for d in docs:
        d["id"] = str(d["_id"])
        d.pop("_id", None)
    return docs
