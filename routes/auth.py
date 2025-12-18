
# routes/auth.py

from datetime import datetime
from dotenv import load_dotenv
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm

from models.user import UserSignup, UserLogin
from utils.security import hash_password, verify_password, get_current_user
from utils.jwt_handler import create_access_token
from db import db

load_dotenv()

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/token")
async def token(form_data: OAuth2PasswordRequestForm = Depends()):
    """
    Swagger UI Authorize uses this endpoint.
    Put EMAIL in 'username' field, and your password in 'password'.
    """
    email = form_data.username
    password = form_data.password

    user = await db["users"].find_one({"email": email})
    if not user or not verify_password(password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = create_access_token(
        data={
            "sub": str(user["_id"]),
            "email": user.get("email"),
            "role": user.get("role", "user"),
        }
    )
    return {"access_token": token, "token_type": "bearer"}

@router.post("/signup")
async def signup(data: UserSignup):
    # Ensure unique email
    if await db["users"].find_one({"email": data.email}):
        raise HTTPException(status_code=400, detail="Email already exists")

    # Optional: enforce unique username if present
    if getattr(data, "username", None):
        if await db["users"].find_one({"username": data.username}):
            raise HTTPException(status_code=400, detail="Username already exists")

    # Pydantic v1 vs v2 compatibility
    user_doc = getattr(data, "model_dump", None)
    user_doc = user_doc() if callable(user_doc) else data.dict()

    user_doc["password"] = hash_password(user_doc["password"])
    user_doc["created_at"] = datetime.utcnow()
    user_doc.setdefault("role", "user")

    result = await db["users"].insert_one(user_doc)
    return {"message": "User created", "id": str(result.inserted_id)}

@router.post("/login")
async def login(data: UserLogin):
    """
    Custom JSON login endpoint for frontends (not used by Swagger Authorize).
    Send JSON:
    {"email": "...", "password": "..."}
    """
    email = getattr(data, "email", None) or getattr(data, "username", None)
    if not email:
        raise HTTPException(status_code=422, detail="Email is required")

    user = await db["users"].find_one({"email": email})
    if not user or not verify_password(data.password, user["password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = create_access_token(
        data={"sub": str(user["_id"]), "email": user.get("email"), "role": user.get("role", "user")}
    )
    return {"access_token": token, "token_type": "bearer"}

@router.post("/logout")
async def logout():
    return {"message": "Logged out"}

@router.get("/me")
async def me(current_user: dict = Depends(get_current_user)):
    return {"message": "Authorized", "user": current_user}

