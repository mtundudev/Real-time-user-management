from fastapi import APIRouter,Depends
from app.schemas.user import UserCreate,UserUpdate,UserResponse
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.user import UserServices
from app.models.user import User
from typing import List
from app.core.security import get_current_user


router=APIRouter(prefix="/user",tags=["User"])


@router.post("/",response_model=UserResponse)
def user_register(data:UserCreate,db:Session=Depends(get_db)):
    return UserServices.user_register(data,db)


@router.get("/alluser",response_model=List[UserResponse])
def user_list(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return UserServices.all_user(db)

@router.get("/{user_id}",response_model=UserResponse)
def single_user(user_id:int,db:Session=Depends(get_db)):
    return UserServices.single_user(db,user_id)


@router.put("/{user_id}",response_model=UserResponse)
def user_update(user_id:int,data:UserUpdate,db:Session=Depends(get_db)):
    return UserServices.update_user(data,db,user_id)

@router.delete("/{user_id}")
def user_delete(user_id:int,db:Session=Depends(get_db)):
    return UserServices.delete_user(db,user_id)


