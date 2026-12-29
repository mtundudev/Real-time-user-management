from fastapi.security import OAuth2PasswordRequestForm
from app.services.auth import login_user
from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.core.database import get_db


router=APIRouter(tags=["Auth"],prefix="/user")

@router.post("/login")
def login(data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    return login_user(data.username,data.password,db)





