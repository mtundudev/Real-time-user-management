from pydantic import BaseModel,EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    full_name:str
    email:EmailStr
    password:str


class UserUpdate(BaseModel):
    full_name:Optional[str]=None
    email:Optional[EmailStr]=None

class UserResponse(BaseModel):
    id:int
    full_name:str
    email:EmailStr
    is_verified:bool
    is_approved:bool
    created_at:datetime
    updated_at:datetime   
        