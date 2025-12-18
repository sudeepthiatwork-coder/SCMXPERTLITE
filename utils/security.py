
# utils/security.py

from typing import Optional
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from bson import ObjectId

from utils.jwt_handler import decode_access_token
from db import db

# ----- Password hashing helpers -----
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# ----- OAuth2 bearer scheme for Swagger -----
# IMPORTANT: must match the actual route `/auth/token`
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

# ----- Current user -----
async def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    """
    Validates Bearer token, loads user from DB.
    Expects token payload to have 'sub' as user id (string) and optionally 'email'.
    """
    if not token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )

    sub = payload.get("sub")
    email = payload.get("email")

    user_doc = None
    if sub:
        # Try ObjectId, fallback to plain string id
        try:
            user_doc = await db["users"].find_one({"_id": ObjectId(sub)})
        except Exception:
            user_doc = await db["users"].find_one({"_id": sub})

    if not user_doc and email:
        user_doc = await db["users"].find_one({"email": email})

    if not user_doc:
        raise HTTPException(status_code=401, detail="User not found")

    return {
        "id": str(user_doc["_id"]),
        "email": user_doc.get("email"),
        "username": user_doc.get("username"),
        "role": user_doc.get("role", "user"),
    }

# ----- Role guards -----
async def admin_required(current_user: dict = Depends(get_current_user)) -> dict:
    if current_user.get("role") != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin access required")
    return current_user

async def user_required(current_user: dict = Depends(get_current_user)) -> dict:
    if not current_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authenticated")
    if current_user.get("role") not in ("user", "admin"):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="User access required")
    return current_user
