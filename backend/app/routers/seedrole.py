from app.services.roleseed import seed_role,seed_admin
from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.core.database import get_db


router=APIRouter(tags=["Seeeding roles"],prefix="/role")


@router.post("/")
def roles(db:Session=Depends(get_db)):
    return seed_role(db)

@router.post("/admin")
def admin(db:Session=Depends(get_db)):
    return seed_admin(db) 
