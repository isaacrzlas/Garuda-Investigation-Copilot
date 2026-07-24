from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.common import ApiResponse
from app.schemas.dashboard import DashboardSummary
from app.services.audit_service import AuditService
from app.services.dashboard_service import DashboardService


router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary", response_model=ApiResponse[DashboardSummary])
def get_dashboard_summary(db: Session = Depends(get_db)) -> ApiResponse[DashboardSummary]:
    summary = DashboardService(db).get_summary()
    AuditService(db).record("view_dashboard_summary", "dashboard")
    return ApiResponse(success=True, message="Dashboard summary retrieved successfully.", data=summary)

