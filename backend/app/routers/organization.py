from fastapi import APIRouter,Depends,Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.organization import CreateOrganization,UpdateOrganization,ResponseOrganization,OrgPagination,AchieveOrganization
from app.services.organization import OrganizationService
from typing import Literal
from app.core.security import get_current_user
from app.models.user import User


router=APIRouter(tags=["Organization"],prefix="/org")


@router.post("/",response_model=ResponseOrganization)
def creare_org(
    data:CreateOrganization,db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
    ):
    return OrganizationService.create_org(data,db,current_user)

@router.get("/all_org",response_model=OrgPagination)
def all_org(
    search:str|None=None,
    page:int=Query(1,ge=1),
    limit:int=Query(10,ge=10,le=100),
    order:Literal["asc","desc"]="desc",
    db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)
    ):
    return OrganizationService.all_org(db,page,limit,search,order,current_user)

@router.get("/{org_id}",response_model=ResponseOrganization)
def single_org(org_id:int,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return OrganizationService.one_org(db,org_id,current_user)


@router.patch("/{org_id}",response_model=ResponseOrganization)
def achieve_org(
    org_id:int,data:AchieveOrganization,db:Session=Depends(get_db),
    current_user:User=Depends(get_current_user)):
    return OrganizationService.achieve_org(data,db,org_id,current_user)


@router.put("/{org_id}",response_model=ResponseOrganization)
def update_org(org_id:int,data:UpdateOrganization,
               db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    return OrganizationService.update_org(data,db,org_id,current_user)


# @router.delete("/{org_id}")
# def delete_org(org_id:int,db:Session=Depends(get_db),
#                current_user:User=Depends(get_current_user)):
#     return OrganizationService.delete_org(db,org_id,current_user)
