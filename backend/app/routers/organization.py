from fastapi import APIRouter,Depends,Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.organization import CreateOrganization,UpdateOrganization,ResponseOrganization,OrgPagination
from app.services.organization import OrganizationService
from typing import Literal
from app.core.security import required_role,get_current_user
from app.models.user import User

user_required=required_role(["user","admin","super_admin"])


router=APIRouter(tags=["Organization"],prefix="/org")


@router.post("/",response_model=ResponseOrganization)
def creare_org(
    data:CreateOrganization,db:Session=Depends(get_db),
    current_user:User=Depends(user_required)
    ):
    return OrganizationService.create_org(data,db,current_user)

@router.get("/all_org",response_model=OrgPagination)
def all_org(
    search:str|None=None,
    page:int=Query(1,ge=1),
    limit:int=Query(10,ge=10,le=100),
    order:Literal["asc","desc"]="desc",
    db:Session=Depends(get_db),
    current_user:User=Depends(user_required)
    ):
    return OrganizationService.all_org(db,page,limit,search,order,current_user)

@router.get("/{org_id}",response_model=ResponseOrganization)
def single_org(org_id:int,db:Session=Depends(get_db),current_user:User=Depends(user_required)):
    return OrganizationService.one_org(db,org_id,current_user)


@router.patch("/{org_id}/archive",response_model=ResponseOrganization)
def archieve_org(
    org_id:int,db:Session=Depends(get_db),
    current_user:User=Depends(user_required)):
    return OrganizationService.archive_org(db,org_id,current_user)


@router.put("/{org_id}",response_model=ResponseOrganization)
def update_org(org_id:int,data:UpdateOrganization,
               db:Session=Depends(get_db),current_user:User=Depends(user_required)):
    return OrganizationService.update_org(data,db,org_id,current_user)


# @router.delete("/{org_id}")
# def delete_org(org_id:int,db:Session=Depends(get_db),
#                current_user:User=Depends(user_required)):
#     return OrganizationService.delete_org(db,org_id,current_user)
