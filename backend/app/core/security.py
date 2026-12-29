from datetime import datetime,timezone,timedelta
from app.core.config import settings
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from app.core.database import get_db
from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from app.models.user import User


aouth2_schema=OAuth2PasswordBearer(tokenUrl="/user/login")


def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=settings.EXPIRE_ACCESS_TOKEN)
    to_encode.update({"exp":expire})

    token=jwt.encode(to_encode,settings.SECRET_KEY,algorithm=settings.ALGORITHM)
    return token


def decode_token(token:str):
    try:
        payload=jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHM])
        return payload
    except JWTError:
        return None

def get_current_user(token:str=Depends(aouth2_schema),db:Session=Depends(get_db)):
    payload=decode_token(token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="expired or invalid token") 
    user_id=payload.get("sub")
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="token has no user information")   
    user=db.query(User).filter(User.id==int(user_id)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no available user information")
    if not user.is_verified or not user.is_approved:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="user account is not active")
    return user