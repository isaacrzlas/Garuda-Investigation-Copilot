from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies import get_current_user, request_ip
from app.models.user import User
from app.schemas.auth import LoginRequest, LoginResponse, UserRead
from app.schemas.common import ApiResponse
from app.services.audit_service import AuditService
from app.services.auth_service import AuthService


router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=ApiResponse[LoginResponse])
def login(request_body: LoginRequest, request: Request, db: Session = Depends(get_db)) -> ApiResponse[LoginResponse]:
    auth_service = AuthService(db)
    response = auth_service.authenticate(request_body.email, request_body.password)
    if not response:
        AuditService(db).record(
            "failed_login",
            "auth",
            actor=request_body.email,
            ip_address=request_ip(request),
        )
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    AuditService(db).record(
        "login",
        "auth",
        actor=response.user.email,
        user_id=response.user.id,
        ip_address=request_ip(request),
    )
    return ApiResponse(success=True, message="Login successful.", data=response)


@router.get("/me", response_model=ApiResponse[UserRead])
def me(user: User = Depends(get_current_user), db: Session = Depends(get_db)) -> ApiResponse[UserRead]:
    return ApiResponse(success=True, message="Current user retrieved.", data=AuthService(db).to_user_read(user))
