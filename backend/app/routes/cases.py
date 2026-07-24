from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.cases import CaseSearchFilters, CrimeCaseListItem, CrimeCaseRead
from app.schemas.common import ApiResponse, PaginatedResponse, PaginationMeta
from app.services.audit_service import AuditService
from app.services.case_service import CaseService


router = APIRouter(prefix="/cases", tags=["cases"])


@router.get("", response_model=ApiResponse[PaginatedResponse[CrimeCaseListItem]])
def search_cases(
    query: str | None = None,
    district: str | None = None,
    police_station: str | None = None,
    crime_type: str | None = None,
    status: str | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
) -> ApiResponse[PaginatedResponse[CrimeCaseListItem]]:
    filters = CaseSearchFilters(
        query=query,
        district=district,
        police_station=police_station,
        crime_type=crime_type,
        status=status,
        page=page,
        page_size=page_size,
    )
    cases, total = CaseService(db).search_cases(filters)
    AuditService(db).record("search_cases", "case", metadata=filters.model_dump(mode="json"))
    return ApiResponse(
        success=True,
        message="Cases retrieved successfully.",
        data=PaginatedResponse(
            items=[CrimeCaseListItem.model_validate(case) for case in cases],
            pagination=PaginationMeta(page=page, page_size=page_size, total=total),
        ),
    )


@router.get("/{case_id}", response_model=ApiResponse[CrimeCaseRead])
def get_case(case_id: int, db: Session = Depends(get_db)) -> ApiResponse[CrimeCaseRead]:
    case = CaseService(db).get_case(case_id)
    if not case:
        raise HTTPException(status_code=404, detail="Case not found.")
    AuditService(db).record("view_case", "case", resource_id=str(case_id))
    return ApiResponse(success=True, message="Case retrieved successfully.", data=CrimeCaseRead.model_validate(case))

