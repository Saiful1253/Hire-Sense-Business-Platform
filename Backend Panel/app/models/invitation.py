from datetime import datetime, timezone
from typing import Optional

from beanie import Document
from pydantic import EmailStr, Field


class Invitation(Document):
    email: EmailStr
    organization_id: str
    invited_by: str

    role: str = "recruiter"

    token_hash: str
    is_accepted: bool = False

    expires_at: datetime
    accepted_at: Optional[datetime] = None

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    class Settings:
        name = "invitations"