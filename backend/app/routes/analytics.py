from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.analytics import AnalyticsFilters, AnalyticsSummary, IntelligenceAnalytics
from app.schemas.common import ApiResponse
from app.services.analytics_service import AnalyticsService
from app.services.audit_service import AuditService


router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/summary", response_model=ApiResponse[AnalyticsSummary])
def get_analytics_summary(
    district: str | None = None,
    police_station: str | None = None,
    crime_type: str | None = None,
    status: str | None = None,
    db: Session = Depends(get_db),
) -> ApiResponse[AnalyticsSummary]:
    filters = AnalyticsFilters(
        district=district,
        police_station=police_station,
        crime_type=crime_type,
        status=status,
    )
    summary = AnalyticsService(db).get_summary(filters)
    AuditService(db).record("view_analytics_summary", "analytics", metadata=filters.model_dump())
    return ApiResponse(success=True, message="Analytics summary retrieved successfully.", data=summary)


@router.get("/intelligence", response_model=ApiResponse[IntelligenceAnalytics])
def get_intelligence(
    district: str | None = None,
    police_station: str | None = None,
    crime_type: str | None = None,
    status: str | None = None,
    db: Session = Depends(get_db),
) -> ApiResponse[IntelligenceAnalytics]:
    filters = AnalyticsFilters(
        district=district,
        police_station=police_station,
        crime_type=crime_type,
        status=status,
    )
    intelligence = AnalyticsService(db).get_intelligence(filters)
    AuditService(db).record("view_predictive_intelligence", "analytics", metadata=filters.model_dump())
    return ApiResponse(success=True, message="Predictive intelligence retrieved successfully.", data=intelligence)
