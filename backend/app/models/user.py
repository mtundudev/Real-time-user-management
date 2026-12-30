from app.core.database import Base
from sqlalchemy import Column,Integer,DateTime,String,Boolean
from datetime import datetime,timezone
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True)
    full_name=Column(String,nullable=False)
    email=Column(String,nullable=False,unique=True)
    hashed_password=Column(String,nullable=False)
    role=Column(String,nullable=True)
    is_verified=Column(Boolean,default=False,nullable=False)
    is_approved=Column(Boolean,default=False,nullable=False)
    created_at=Column(DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    updated_at=Column(
        DateTime(timezone=True),
        default=lambda:datetime.now(timezone.utc),
        onupdate=lambda:datetime.now(timezone.utc))


    userrole=relationship("UserRole",back_populates="user",cascade="all, delete-orphan")
    org=relationship("Organization",back_populates="user",cascade="all, delete-orphan")
