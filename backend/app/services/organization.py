import math

from fastapi import HTTPException, status
from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.models.organization import Organization
from app.models.role import Role
from app.models.roleuser import UserRole
from app.models.user import User
from app.schemas.organization import CreateOrganization, UpdateOrganization


class OrganizationService:
    @staticmethod
    def _is_super_admin(db: Session, current_user: User) -> bool:
        return (
            db.query(Role.id)
            .join(UserRole, UserRole.role_id == Role.id)
            .filter(
                UserRole.user_id == current_user.id,
                Role.name == "super_admin",
            )
            .first()
            is not None
        )

    @staticmethod
    def _get_accessible_org(
        db: Session, org_id: int, current_user: User
    ) -> Organization:
        query = db.query(Organization).filter(Organization.id == org_id)
        if not OrganizationService._is_super_admin(db, current_user):
            query = query.filter(Organization.owner_id == current_user.id)

        org = query.first()
        if org is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Organization not found",
            )
        return org

    @staticmethod
    def create_org(
        data: CreateOrganization, db: Session, current_user: User
    ) -> Organization:
        org = Organization(
            name=data.name,
            description=data.description,
            owner_id=current_user.id,
        )
        db.add(org)
        db.commit()
        db.refresh(org)
        return org

    @staticmethod
    def all_org(
        db: Session,
        page: int,
        limit: int,
        search: str | None,
        order: str,
        current_user: User,
    ) -> dict:
        query = db.query(Organization).filter(Organization.status == "active")

        # super_admin can view all active organizations; other users see only their own.
        if not OrganizationService._is_super_admin(db, current_user):
            query = query.filter(Organization.owner_id == current_user.id)

        if search and search.strip():
            term = f"%{search.strip()}%"
            query = query.filter(
                or_(
                    Organization.name.ilike(term),
                    Organization.description.ilike(term),
                )
            )

        if order == "asc":
            query = query.order_by(Organization.id.asc())
        else:
            query = query.order_by(Organization.id.desc())

        total = query.count()
        total_page = math.ceil(total / limit) if total else 0
        organizations = query.offset((page - 1) * limit).limit(limit).all()

        return {
            "page": page,
            "limit": limit,
            "total": total,
            "total_page": total_page,
            "has_next": page < total_page,
            "has_previous": page > 1 and total_page > 0,
            "organizations": organizations,
        }

    @staticmethod
    def one_org(db: Session, org_id: int, current_user: User) -> Organization:
        return OrganizationService._get_accessible_org(db, org_id, current_user)

    @staticmethod
    def update_org(
        data: UpdateOrganization,
        db: Session,
        org_id: int,
        current_user: User,
    ) -> Organization:
        changes = data.model_dump(exclude_unset=True)
        if not changes:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Provide at least one field to update",
            )

        if "name" in changes:
            name = changes["name"]
            if name is None or not name.strip():
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="Organization name cannot be blank",
                )
            changes["name"] = name.strip()

        org = OrganizationService._get_accessible_org(db, org_id, current_user)
        if org.status == "archived":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Archived organizations cannot be updated",
            )

        for field, value in changes.items():
            setattr(org, field, value)

        db.commit()
        db.refresh(org)
        return org

    @staticmethod
    def archive_org(
        db: Session, org_id: int, current_user: User
    ) -> Organization:
        org = OrganizationService._get_accessible_org(db, org_id, current_user)
        if org.status == "archived":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Organization is already archived",
            )

        org.status = "archived"
        db.commit()
        db.refresh(org)
        return org
