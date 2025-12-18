
# models/user.py

from pydantic import BaseModel, EmailStr
from typing import Optional

class UserSignup(BaseModel):
    username: Optional[str] = None
    email: EmailStr
    password: str
    role: Optional[str] = "user"

class UserLogin(BaseModel):
    email: EmailStr
    password: str
