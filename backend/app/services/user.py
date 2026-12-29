from fastapi import HTTPException,status
from app.schemas.user import UserCreate,UserUpdate
from sqlalchemy.orm import Session
from app.models.user import User
class UserServices:
    @staticmethod
    def user_register(data:UserCreate,db:Session):
        userexist=db.query(User).filter(User.email==data.email).first()
        if userexist:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="user with that email already exist")
        user=User(
            full_name=data.full_name,
            email=data.email,
            hashed_password=data.password
        )

        db.add(user)
        db.commit()
        db.refresh(user)

        return user


    @staticmethod
    def all_user(db:Session):
        return db.query(User).all()    

    @staticmethod
    def single_user(db:Session,user_id):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id of {user_id} not found")
        return user    

    @staticmethod
    def update_user(data:User,db:Session,user_id):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id of {user_id} not found")
        user.full_name=data.full_name
        user.email=data.email

        db.commit()
        db.refresh(user)
        return user    

    @staticmethod
    def delete_user(db:Session,user_id):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id of {user_id} not found")
        db.delete(user)
        db.commit()

        return {
            "message":f"user with is of {user_id} deleted successfuly"
        }   