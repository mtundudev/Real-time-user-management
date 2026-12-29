from sqlalchemy.orm import Session
from app.models.user import User
from fastapi import HTTPException,status
from app.core.security import create_access_token,Hashing



def login_user(email:str,password:str,db:Session):
    user=db.query(User).filter(User.email==email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="wrong email or password")
    if not Hashing.Verify_password(password,user.hashed_password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="wrong email or password")
    if not user.is_verified or not user.is_approved:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="wait for admin approve")
    token=create_access_token({"sub":str(user.id)})

    return {
        "access_token":token,
        "token_type":"Bearer"
    }
    