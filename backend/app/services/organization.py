from app.schemas.organization import CreateOrganization,UpdateOrganization
from sqlalchemy.orm import Session
from app.models.organization import Organization
from fastapi import HTTPException,status
from sqlalchemy import or_
from app.models.user import User
from app.models.role import Role
from app.models.roleuser import UserRole
import math


class OrganizationService:
    @staticmethod
    def create_org(data:CreateOrganization,db:Session,current_user:User):
        # orgexist=db.query(Organization).filter(Organization.name==data.name).first()
        # if orgexist:
        #     raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="organisation name already exist")
        org=Organization(
            name=data.name,
            description=data.description,
            owner_id=current_user.id
        )
        db.add(org)
        db.commit()
        db.refresh(org)

        return org

    @staticmethod
    def  all_org(db:Session,page,limit,search,order,current_user:User):
        org=db.query(Organization)
        org=org.filter(Organization.owner_id==current_user.id,Organization.status=="active")
        if search:
            term=f"%{search}%"
            org=org.filter(
                or_(Organization.name.ilike(term),Organization.description.ilike(term)))
        if order:

            if order=="desc":
                org=org.order_by(Organization.id.desc())
            else:
                org=org.order_by(Organization.id.asc())
        else:
            org=org.order_by(Organization.created_at)

        total=org.count()
        total_page= math.ceil(total/limit)
        offset=(page-1)*limit 

        org=org.offset(offset).limit(limit).all()
        

        return {
            "page":page,
            "total":total,
            "limit":limit,
            "total_page":total_page,
            "has_next":page<total_page,
            "has_previous":page>1,
            "organizations":org
        }              

    @staticmethod
    def one_org(db:Session,org_id,current_user:User):
        org=db.query(Organization).filter(Organization.id==org_id).first()
        if not org:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")
        is_admin=db.query(
            Role).join(
                UserRole,UserRole.role_id==Role.id).filter(
                    UserRole.user_id==current_user.id,Role.name=="super_admin").first()      
        if not is_admin and org.owner_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")
        return org

    @staticmethod
    def update_org(data:UpdateOrganization,db:Session,org_id,current_user:User):
        org=db.query(Organization).filter(Organization.id==org_id).first()
        if not org:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")
        is_admin=db.query(
            Role).join(
                UserRole,UserRole.role_id==Role.id).filter(
                    UserRole.user_id==current_user.id,Role.name=="super_admin").first()      
        if not is_admin and org.owner_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")
        if org.status=="archived":
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Organization is archived")
        for field,value in data.model_dump(exclude_unset=True).items():
            setattr(org,field,value)

        db.commit()
        db.refresh(org)
        return org

    # @staticmethod
    # def delete_org(db:Session,org_id,current_user:User):
    #     org=db.query(Organization).filter(Organization.id==org_id).first()
    #     if not org:
    #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")
    #     is_admin=db.query(
    #         Role).join(
    #             UserRole,UserRole.role_id==Role.id).filter(
    #                 UserRole.user_id==current_user.id,Role.name=="super_admin").first()      
    #     if not is_admin and org.owner_id != current_user.id:                
    #         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")    
    #     db.delete(org)
    #     db.commit()
    #     return{
    #         "message":f"organization deleted successfuly"
    #    }

    @staticmethod
    def archieve_org(db:Session,org_id,current_user:User):
        org=db.query(Organization).filter(Organization.id==org_id).first()
        if not org:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")
        if org.status=="archived":
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="Organization is archived")                
        is_admin=db.query(
            Role).join(
                UserRole,UserRole.role_id==Role.id).filter(
                    UserRole.user_id==current_user.id,Role.name=="super_admin").first()      
        if not is_admin and org.owner_id != current_user.id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"organization with id of {org_id} not found")    
      
        org.status="archived"
        db.commit()
        db.refresh(org)
        return org
