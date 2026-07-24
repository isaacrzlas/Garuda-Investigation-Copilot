import json

from sqlalchemy.orm import Session

from app.models.audit import AuditLog


class AuditService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def record(
        self,
        action: str,
        resource_type: str,
        actor: str = "system",
        user_id: int | None = None,
        resource_id: str | None = None,
        ip_address: str | None = None,
        metadata: dict[str, object] | None = None,
    ) -> None:
        entry = AuditLog(
            actor=actor,
            user_id=user_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            ip_address=ip_address,
            metadata_json=json.dumps(metadata or {}),
        )
        self.db.add(entry)
        self.db.commit()
