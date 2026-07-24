from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AuditLogRead(BaseModel):
    id: int
    actor: str
    user_id: int | None
    action: str
    resource_type: str
    resource_id: str | None
    ip_address: str | None
    metadata_json: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
