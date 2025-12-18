
# routes/shipments.py

from datetime import datetime
from bson import ObjectId
from dotenv import load_dotenv
from fastapi import APIRouter, Depends, HTTPException

from models.shipment import ShipmentCreate, ShipmentUpdate
from utils.security import admin_required, user_required
from db import db

load_dotenv()

router = APIRouter(prefix="/shipments", tags=["Shipments"])

@router.post("/")
async def create_shipment(data: ShipmentCreate, current_user=Depends(user_required)):
    # Pydantic v1 vs v2 compatibility
    doc = getattr(data, "model_dump", None)
    doc = doc(by_alias=True) if callable(doc) else data.dict(by_alias=True)

    doc["created_at"] = datetime.utcnow()
    # Use email as creator (consistent with auth)
    doc["created_by"] = current_user.get("email") or current_user.get("username")
    doc["status"] = doc.get("status", "active")

    result = await db["shipments"].insert_one(doc)
    return {"message": "Shipment created", "id": str(result.inserted_id)}

@router.get("/")
async def list_shipments(current_user=Depends(admin_required)):
    items = await db["shipments"].find().to_list(1000)
    for it in items:
        it["id"] = str(it["_id"])
        it.pop("_id", None)
    return items

@router.get("/my")
async def my_shipments(current_user=Depends(user_required)):
    creator = current_user.get("email") or current_user.get("username")
    items = await db["shipments"].find({"created_by": creator}).to_list(1000)
    for it in items:
        it["id"] = str(it["_id"])
        it.pop("_id", None)
    return items

@router.put("/{shipment_id}")
async def update_shipment(shipment_id: str, data: ShipmentUpdate, current_user=Depends(admin_required)):
    # Build query by id (ObjectId or plain)
    try:
        query = {"_id": ObjectId(shipment_id)}
    except Exception:
        query = {"_id": shipment_id}

    # Pydantic v1 vs v2 compatibility
    update_doc = getattr(data, "model_dump", None)
    update_doc = update_doc(exclude_none=True, exclude_unset=True) if callable(update_doc) else data.dict(exclude_none=True)

    result = await db["shipments"].update_one(query, {"$set": update_doc})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return {"message": "Shipment updated"}
