from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from uuid import uuid4

class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    name: str
    email: EmailStr
    age: Optional[int] = None

    class Config:
        orm_mode = True
