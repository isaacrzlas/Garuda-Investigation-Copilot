from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies import get_optional_user, request_ip
from app.models.user import User
from app.schemas.common import ApiResponse
from app.schemas.network import NetworkGraph
from app.services.audit_service import AuditService
from app.services.network_service import NetworkService


router = APIRouter(prefix="/network", tags=["network"])


@router.get("/graph", response_model=ApiResponse[NetworkGraph])
def graph(
    request: Request,
    district: str | None = None,
    crime_type: str | None = None,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_optional_user),
) -> ApiResponse[NetworkGraph]:
    graph_data = NetworkService(db).build_graph(district=district, crime_type=crime_type)
    AuditService(db).record(
        "view_network_graph",
        "network",
        actor=user.email if user else "anonymous",
        user_id=user.id if user else None,
        ip_address=request_ip(request),
        metadata={"district": district, "crime_type": crime_type},
    )
    return ApiResponse(success=True, message="Network graph generated.", data=graph_data)
