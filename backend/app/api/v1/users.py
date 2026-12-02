"""RBAC-protected user management endpoints."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import require_roles
from app.models.audit_log import AuditLog
from app.models.user import User, UserRole
from app.schemas.user import RoleUpdateRequest, UserPublic

router = APIRouter(prefix="/users", tags=["Users & RBAC"])


@router.get("", response_model=list[UserPublic])
def list_users(
    db: Session = Depends(get_db),
    _: User = Depends(require_roles(UserRole.ADMIN, UserRole.HR, UserRole.RECRUITER)),
) -> list[UserPublic]:
    users = db.scalars(select(User).order_by(User.created_at.desc())).all()
    return [UserPublic.model_validate(u) for u in users]


@router.patch("/{user_id}/role", response_model=UserPublic)
def update_user_role(
    user_id: UUID,
    payload: RoleUpdateRequest,
    db: Session = Depends(get_db),
    admin_user: User = Depends(require_roles(UserRole.ADMIN)),
) -> UserPublic:
    target = db.get(User, user_id)
    if target is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found.",
        )

    previous_role = target.role.value
    target.role = payload.role
    target.token_version += 1
    db.add(
        AuditLog(
            actor_id=admin_user.id,
            action="rbac.role_updated",
            resource_type="user",
            resource_id=str(target.id),
            details={"from": previous_role, "to": payload.role.value},
        )
    )
    db.commit()
    db.refresh(target)
    return UserPublic.model_validate(target)
