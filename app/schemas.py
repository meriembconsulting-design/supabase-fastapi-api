# app/schemas.py
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserAuth(BaseModel):
    email: EmailStr
    password: str


class ClientBase(BaseModel):
    name: str
    email: EmailStr

class ClientCreate(ClientBase):
    pass

class Client(ClientBase):
    id: str
    created_at: Optional[datetime]

    class Config:
        from_attributes = True  # <-- anciennement orm_mode