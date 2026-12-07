
import secrets
import hashlib
from datetime import datetime, timedelta, timezone

from app.models.user import User
from app.models.organization import Organization
from app.models.invitation import Invitation

from app.schemas.auth import RegisterRequest, CreateInvitationRequest
from app.core.security import hash_password, verify_password, create_access_token

from app.schemas.auth import LoginRequest
from app.core.security import verify_password


async def register_user(data: RegisterRequest):
    existing_user = await User.find_one(
        User.email == data.email
    )

    if existing_user:
        raise ValueError("Email already registered")

    organization = Organization(
        name=data.organization_name,
        slug=data.organization_name.lower().replace(" ", "-"),
        owner_user_id="pending",
    )

    await organization.insert()

    user = User(
        full_name=data.full_name,
        email=data.email,
        password_hash=hash_password(data.password),
        role="recruiter",
        organization_id=str(organization.id),
    )

    await user.insert()

    organization.owner_user_id = str(user.id)
    await organization.save()

    return {
        "message": "Registration successful",
        "user_id": str(user.id),
        "organization_id": str(organization.id),
    }


async def create_invitation(
    data: CreateInvitationRequest,
    organization_id: str,
    invited_by: str,
):
    existing_user = await User.find_one(
        User.email == data.email
    )

    if existing_user:
        raise ValueError("User with this email already exists")

    existing_invitation = await Invitation.find_one(
        Invitation.email == data.email,
        Invitation.organization_id == organization_id,
        Invitation.is_accepted == False,
    )

    if existing_invitation:
        raise ValueError(
            "An active invitation already exists for this email"
        )

    raw_token = secrets.token_urlsafe(32)
    token_hash = hashlib.sha256(raw_token.encode()).hexdigest()

    invitation = Invitation(
        email=data.email,
        organization_id=organization_id,
        invited_by=invited_by,
        token_hash=token_hash,
        expires_at=datetime.now(timezone.utc) + timedelta(days=7),
    )

    await invitation.insert()

    return {
        "message": "Recruiter invitation created",
        "email": data.email,
        "invitation_token": raw_token,
        "expires_at": invitation.expires_at.isoformat(),
    }


async def login_user(data: LoginRequest):
    user = await User.find_one(
        User.email == data.email
    )

    if not user:
        raise ValueError("Invalid email or password")

    if not user.is_active:
        raise ValueError("Account is inactive")

    if not verify_password(
        data.password,
        user.password_hash
    ):
        raise ValueError("Invalid email or password")

    access_token = create_access_token(
        user_id=str(user.id),
        role=user.role,
        organization_id=user.organization_id,
    )

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": str(user.id),
            "full_name": user.full_name,
            "email": user.email,
            "role": user.role,
            "organization_id": user.organization_id,
        },
    }

    user = await User.find_one(
        User.email == data.email
    )

    if not user:
        raise ValueError("Invalid email or password")

    if not user.is_active:
        raise ValueError("Account is inactive")

    if not verify_password(
        data.password,
        user.password_hash
    ):
        raise ValueError("Invalid email or password")

    return {
        "message": "Login successful",
        "user_id": str(user.id),
        "role": user.role,
        "organization_id": user.organization_id,
    }
