from datetime import datetime, timezone

from beanie import Document
from pydantic import Field


class Organization(Document):
    name: str = Field(min_length=2, max_length=150)
    slug: str = Field(min_length=2, max_length=100)

    owner_user_id: str

    is_active: bool = True

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    class Settings:
        name = "organizations"