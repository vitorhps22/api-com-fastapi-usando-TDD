from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    age: Optional[int] = None

class UserRead(UserCreate):
    id: str

    class Config:
        orm_mode = True
