# db.py
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")
MONGO_DB = os.getenv("DATABASE_NAME")

client = AsyncIOMotorClient(MONGO_URI)
db = client[MONGO_DB]


user = os.getenv("user_collection")
shipment = os.getenv("shipments_collection")
device = os.getenv("device_collection")


users = db[user]
shipment = db[shipment]
device = db[device] 

