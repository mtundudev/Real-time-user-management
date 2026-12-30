from fastapi import APIRouter,Depends,Query
from app.schemas.user import UserCreate,UserUpdate,UserResponse,UserPagination
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.user import UserServices
from app.models.user import User
from typing import Literal
from app.core.security import get_current_user,required_role

admin_required=required_role(["admin","super_admin"])
user_required=required_role(["user","admin","super_admin"])


router=APIRouter(prefix="/user",tags=["User"])


@router.post("/",response_model=UserResponse)
def user_register(data:UserCreate,db:Session=Depends(get_db)):
    return UserServices.user_register(data,db)

@router.get("/authme",response_model=UserResponse)
def my_profile(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return UserServices.my_profile(db,current_user)


@router.get("/alluser",response_model=UserPagination)
def user_list(search:str|None=None,order:Literal["desc","asc"]="desc",page:int=Query(1,ge=1),limit:int=Query(10,ge=10,le=100),db:Session=Depends(get_db),current_user:User=Depends(admin_required)):
    return UserServices.all_user(db,page,limit,search,order)

@router.get("/{user_id}",response_model=UserResponse)
def single_user(user_id:int,db:Session=Depends(get_db),current_user:User=Depends(user_required)):
    return UserServices.single_user(db,user_id,current_user)


@router.put("/{user_id}",response_model=UserResponse)
def user_update(user_id:int,data:UserUpdate,db:Session=Depends(get_db),current_user:User=Depends(user_required)):
    return UserServices.update_user(data,db,user_id,current_user)

@router.delete("/{user_id}")
def user_delete(user_id:int,db:Session=Depends(get_db),current_user:User=Depends(user_required)):
    return UserServices.delete_user(db,user_id,current_user)


