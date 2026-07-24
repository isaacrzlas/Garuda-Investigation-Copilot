from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies import require_permission
from app.models.audit import AuditLog
from app.models.user import User
from app.schemas.audit import AuditLogRead
from app.schemas.common import ApiResponse


router = APIRouter(prefix="/audit", tags=["audit"])


@router.get("/logs", response_model=ApiResponse[list[AuditLogRead]])
def logs(
    action: str | None = None,
    db: Session = Depends(get_db),
    user: User = Depends(require_permission("audit:read")),
) -> ApiResponse[list[AuditLogRead]]:
    statement = select(AuditLog).order_by(AuditLog.created_at.desc()).limit(100)
    if action:
        statement = statement.where(AuditLog.action == action)
    return ApiResponse(
        success=True,
        message="Audit logs retrieved.",
        data=[AuditLogRead.model_validate(log) for log in db.scalars(statement).all()],
    )
