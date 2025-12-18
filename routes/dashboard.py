
# routes/dashboard.py

from fastapi import APIRouter, Depends
from pymongo import DESCENDING
from db import db
from utils.security import admin_required, user_required

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/admin")
async def admin_dashboard(current_user: dict = Depends(admin_required)):
    total_users = await db["users"].count_documents({})
    total_shipments = await db["shipments"].count_documents({})
    total_device_entries = await db["device_data"].count_documents({})

    latest_device = (
        await db["device_data"].find().sort("created_at", DESCENDING).limit(5).to_list(5)
    )

    for d in latest_device:
        d["id"] = str(d["_id"])
        d.pop("_id", None)

    return {
        "total_users": total_users,
        "total_shipments": total_shipments,
        "total_device_entries": total_device_entries,
        "latest_device_data": latest_device,
    }

@router.get("/user")
async def user_dashboard(current_user: dict = Depends(user_required)):
    creator = current_user.get("email") or current_user.get("username")
    shipments = await db["shipments"].find({"created_by": creator}).to_list(100)

    for s in shipments:
        s["id"] = str(s["_id"])
        s.pop("_id", None)

    latest_device = (
        await db["device_data"].find().sort("created_at", DESCENDING).limit(5).to_list(5)
    )
    for d in latest_device:
        d["id"] = str(d["_id"])
        d.pop("_id", None)

    return {"my_shipments": shipments, "latest_device_data": latest_device}
