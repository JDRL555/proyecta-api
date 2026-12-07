from sqlmodel import SQLModel, Field
from typing import Optional
from pydantic import EmailStr, BaseModel

class User(SQLModel, table=True):
    __tablename__: str = "users"

    id: int = Field(default=None, primary_key=True)
    name: str = Field(index=True, nullable=False, min_length=3)
    email: EmailStr = Field(index=True, nullable=False, unique=True)
    password: str = Field(nullable=False, min_length=8)
    phone: Optional[str] = Field(index=True, nullable=True)
    

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    phone: Optional[str] = None

class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: Optional[str] = None