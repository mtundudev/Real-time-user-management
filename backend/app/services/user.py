from fastapi import HTTPException,status
from app.schemas.user import UserCreate,UserUpdate
from sqlalchemy.orm import Session
from app.models.user import User
from app.core.security import Hashing
from app.models.role import Role
from app.models.roleuser import UserRole
from sqlalchemy import or_,desc,asc
import math
class UserServices:
    @staticmethod
    def user_register(data:UserCreate,db:Session):
        userexist=db.query(User).filter(User.email==data.email).first()
        if userexist:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="user with that email already exist")
        role=db.query(Role).filter(Role.name=="user").first()
        user=User(
            full_name=data.full_name,
            email=data.email,
            hashed_password=Hashing.hash_password(data.password),
            role=role.name
        )

        db.add(user)
        db.flush()

        userrole=UserRole(
            user_id=user.id,
            role_id=role.id
        )
        db.add(userrole)
        db.commit()
        db.refresh(user)

        return user


    @staticmethod
    def all_user(db:Session,page:int,limit:int,search:str|None,order:str):
        user=db.query(User)
        if search:
            term=f"%{search}%"
            user=user.filter(
                or_(User.full_name.ilike(term),User.email.ilike(term))
                )
        if order:
            if order=="desc":
                user=user.order_by(User.id.desc())
            else:
                user=user.order_by(User.id.asc())
        else:
            user=user.order_by(User.created_at)

        total=user.count()
        total_page= math.ceil(total/limit)
        offset=(page-1)*limit
        user=user.offset(offset).limit(limit).all()

        return {
            "total_user":total,
            "total_page":total_page,
            "has_next":page<total_page,
            "has_previous":page>1,
            "user":user
        }           
       



    @staticmethod
    def my_profile(db:Session,current_user:User):
        return db.query(User).filter(User.id==current_user.id).first()   

    @staticmethod
    def single_user(db:Session,user_id,current_user:User):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id of {user_id} not found")
        role=db.query(Role).filter(Role.name=="admin").first()
        is_admin=db.query(
            Role).join(UserRole,UserRole.role_id==Role.id).filter(UserRole.user_id==current_user.id,Role.name.in_(["admin","super_admin"])).first()
            
        if not is_admin and user.id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="access denied")
        return user    

    @staticmethod
    def update_user(data:UserUpdate,db:Session,user_id,current_user:User):
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id of {user_id} not found")
        role=db.query(Role).filter(Role.name=="admin").first()
        is_admin=db.query(
            Role).join(UserRole,UserRole.role_id==Role.id).filter(UserRole.user_id==current_user.id,Role.name.in_(["admin","super_admin"])).first()
            
        if not is_admin and user.id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="access denied")        
        user.full_name=data.full_name
        user.email=data.email

        db.commit()
        db.refresh(user)
        return user    

    @staticmethod
    def delete_user(db:Session,user_id,current_user:User):                
        user=db.query(User).filter(User.id==user_id).first()
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,detail=f"user with id of {user_id} not found")
        is_admin=db.query(
            Role).join(UserRole,UserRole.role_id==Role.id).filter(
                UserRole.user_id==current_user.id,Role.name.in_(["admin","super_admin"])).first()
    
        if is_admin and user.id == current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="admin cannot be deleted") 
                
        if not is_admin and user.id != current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="access denied")         
       
        db.delete(user)
        db.commit()

        return {
            "message":f"user with id of {user_id} deleted successfuly"
        }   