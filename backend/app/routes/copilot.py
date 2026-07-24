from fastapi import APIRouter, Depends, HTTPException, Request, Response
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies import get_optional_user, request_ip
from app.models.user import User
from app.schemas.ai import ConversationRead, ConversationTranscript, CopilotRequest, CopilotResponse
from app.schemas.common import ApiResponse
from app.services.audit_service import AuditService
from app.services.copilot_service import CopilotService


router = APIRouter(prefix="/copilot", tags=["copilot"])


@router.post("/query", response_model=ApiResponse[CopilotResponse])
def ask_copilot(
    request_body: CopilotRequest,
    request: Request,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_optional_user),
) -> ApiResponse[CopilotResponse]:
    response = CopilotService(db).handle_message(request_body)
    AuditService(db).record(
        "ai_request",
        "conversation",
        actor=user.email if user else "anonymous",
        user_id=user.id if user else None,
        resource_id=str(response.conversation_id),
        ip_address=request_ip(request),
        metadata={"language": request_body.language},
    )
    return ApiResponse(success=True, message="Garuda response generated successfully.", data=response)


@router.get("/conversations", response_model=ApiResponse[list[ConversationRead]])
def conversations(db: Session = Depends(get_db)) -> ApiResponse[list[ConversationRead]]:
    return ApiResponse(success=True, message="Conversations retrieved.", data=CopilotService(db).list_conversations())


@router.get("/conversations/{conversation_id}/transcript", response_model=ApiResponse[ConversationTranscript])
def transcript(conversation_id: int, db: Session = Depends(get_db)) -> ApiResponse[ConversationTranscript]:
    transcript_data = CopilotService(db).get_transcript(conversation_id)
    if not transcript_data:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    AuditService(db).record("export_conversation_transcript", "conversation", resource_id=str(conversation_id))
    return ApiResponse(success=True, message="Conversation transcript generated.", data=transcript_data)


@router.get("/conversations/{conversation_id}/pdf")
def transcript_pdf(conversation_id: int, db: Session = Depends(get_db)) -> Response:
    pdf_data = CopilotService(db).get_transcript_pdf(conversation_id)
    if not pdf_data:
        raise HTTPException(status_code=404, detail="Conversation not found.")
    AuditService(db).record("export_conversation_pdf", "conversation", resource_id=str(conversation_id))
    return Response(
        content=pdf_data,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="garuda-conversation-{conversation_id}.pdf"'},
    )
