from fastapi import APIRouter

from app.schemas.common import ApiResponse


router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=ApiResponse[dict[str, str]])
def health_check() -> ApiResponse[dict[str, str]]:
    return ApiResponse(success=True, message="Garuda backend is operational.", data={"status": "ok"})

