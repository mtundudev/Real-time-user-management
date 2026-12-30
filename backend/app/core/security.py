from datetime import datetime,timezone,timedelta
from app.core.config import settings
from jose import jwt,JWTError
from sqlalchemy.orm import Session
from app.core.database import get_db
from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from app.models.user import User
from pwdlib import PasswordHash
from app.models.roleuser import UserRole
from app.models.role import Role


Hash=PasswordHash.recommended()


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

def required_role(role_required:list[str]):
    def role_check(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
        roles=db.query(
            Role).join(UserRole,UserRole.role_id==Role.id).filter(UserRole.user_id==current_user.id).all()
        rolename=[ur.name for ur in roles]
        if "admin" in rolename or "super_admin" in rolename:
            return current_user
        if not set(role_required) & set(rolename):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="invalid role")
        return current_user
    return role_check
        


class Hashing:
    @staticmethod
    def hash_password(password):
        return Hash.hash(password)
    @staticmethod
    def Verify_password(plain_password,hashed_password):
        return Hash.verify(plain_password,hashed_password)