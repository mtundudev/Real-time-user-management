from app.models.role import Role
from sqlalchemy.orm import Session
from app.core.security import Hashing
from app.core.config import settings
from app.models.user import User
from app.models.roleuser import UserRole
from fastapi import HTTPException,status

roles=[
    {"name":"user"},
    {"name":"admin"} 
]

def seed_role(db:Session):
    for data in roles:
        existrole=db.query(Role).filter(Role.name==data["name"]).first()
        if existrole:
            continue
        role=Role(
            name=data["name"]
        )

        db.add(role)
    db.commit()  

    return {
        "message":"roles seeded successuly"
    }  


def seed_admin(db:Session):
    admin_exist=db.query(User).filter(User.email=="admin@gmail.com").first()
    role=db.query(Role).filter(Role.name=="admin").first()
    if admin_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="admin already seeded")
    user=User(
        full_name="system admin",
        email="admin@gmail.com",
        hashed_password=Hashing.hash_password(settings.ADMIN_PASSWORD),
        is_approved=True,
        is_verified=True,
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

    return {
        "message":"admin seeded successfuly"
    }