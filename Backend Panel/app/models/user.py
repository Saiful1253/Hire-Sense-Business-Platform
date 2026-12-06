from datetime import datetime, timezone
from typing import Optional

from beanie import Document
from pydantic import EmailStr, Field


class User(Document):
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password_hash: str

    role: str = "recruiter"
    organization_id: Optional[str] = None

    is_active: bool = True
    is_verified: bool = False

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    class Settings:
        name = "users"