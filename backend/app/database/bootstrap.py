from sqlalchemy.exc import SQLAlchemyError

from app.database.base import Base
from app.database.session import SessionLocal, engine
from app.models import AuditLog, CaseEntity, Conversation, ConversationMessage, CrimeCase, Report, User
from app.services.auth_service import AuthService
from app.utils.logger import get_logger


logger = get_logger(__name__)


def bootstrap_database() -> None:
    try:
        Base.metadata.create_all(bind=engine)
        with SessionLocal() as db:
            AuthService(db).ensure_default_users()
    except SQLAlchemyError:
        logger.warning("Database bootstrap skipped because PostgreSQL is unavailable.")
