from pydantic import BaseModel, EmailStr
from typing import Optional

class UserCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str

    class Config:
        from_attributes = True

class LeccionCreate(BaseModel):
    tema: str

class LeccionResponse(BaseModel):
    id: int
    tema: str
    contenido: str

    class Config:
        from_attributes = True

