from app.core.database import Base
from sqlalchemy import Column,String,Integer,ForeignKey,Text,DateTime
from datetime import datetime,timezone
from sqlalchemy.orm import relationship


class Organization(Base):
    __tablename__="organizations"


    id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False,unique=False)
    owner_id=Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),nullable=False)
    description=Column(Text,nullable=True)
    status=Column(String,default="active")
    created_at=Column(
        DateTime(timezone=True),default=lambda:datetime.now(timezone.utc))
    updated_at=Column(
        DateTime(timezone=True),default=lambda:datetime.now(
            timezone.utc),onupdate=lambda:datetime.now(timezone.utc))

    user=relationship("User",back_populates="org")