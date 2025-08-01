from pydantic import BaseModel, EmailStr
from typing import Optional

class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class InventoryItem(BaseModel):
    name: str
    quantity: int
    description: Optional[str] = None
