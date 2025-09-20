from pydantic import BaseModel, EmailStr, Field
from typing import Optional


class Token(BaseModel):
    access_token: str
    token_type: str = 'bearer'


class UserCreate(BaseModel):
    username: str = Field(..., min_length=3)
    email: EmailStr
    password: str = Field(..., min_length=6)


class UserOut(BaseModel):
    id: int
    username: str
    email: EmailStr
    is_admin: bool
    class Config:
        orm_mode = True
        
class SweetBase(BaseModel):
    name: str
    category: str
    price: float
    quantity: int = 0


class SweetCreate(SweetBase):
    pass


class SweetUpdate(BaseModel):
    name: Optional[str]
    category: Optional[str]
    price: Optional[float]
    quantity: Optional[int]


class SweetOut(SweetBase):
    id: int
    owner_id: Optional[int]
    class Config:
        orm_mode = True