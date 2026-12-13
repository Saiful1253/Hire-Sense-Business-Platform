from contextlib import asynccontextmanager
from fastapi import APIRouter, HTTPException
from app.schemas.auth import RegisterRequest
from app.core.dependencies import get_current_user
from app.models.user import User
from app.services.auth_service import register_user
from app.schemas.auth import CreateInvitationRequest
from app.services.auth_service import create_invitation
from app.schemas.auth import LoginRequest
from app.services.auth_service import login_user
from app.schemas.organization import CreateOrganizationRequest
from app.services.organization_service import create_organization
from app.core.dependencies import require_role
from app.models.user import User
from fastapi import Depends

from fastapi import FastAPI

from app.core.database import (
    connect_to_mongodb,
    close_mongodb_connection,
    database,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_to_mongodb()

    app.state.database = database

    yield

    await close_mongodb_connection()


app = FastAPI(
    title="HireSense Business Platform API",
    description="Backend API for HireSense Business Platform",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to HireSense Business Platform API",
        "status": "running",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "HireSense Backend",
        "database": "connected",
    }

@app.post("/api/admin/invitations")
async def invite_recruiter(data: CreateInvitationRequest):
    try:
        result = await create_invitation(
            data=data,
            organization_id="REPLACE_WITH_ORGANIZATION_ID",
            invited_by="REPLACE_WITH_SUPER_ADMIN_ID",
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    

@app.post("/api/auth/login")
async def login(data: LoginRequest):
    try:
        return await login_user(data)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))    


@app.post("/api/admin/organizations")
async def create_organization_endpoint(
    data: CreateOrganizationRequest,
    current_user: User = Depends(require_role("super_admin")),
):
    try:
        return await create_organization(
            data=data,
            owner_user_id=str(current_user.id),
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    
@app.get("/api/auth/me")
async def get_my_profile(
    current_user: User = Depends(get_current_user),
):
    return {
        "id": str(current_user.id),
        "full_name": current_user.full_name,
        "email": current_user.email,
        "role": current_user.role,
        "organization_id": current_user.organization_id,
        "is_active": current_user.is_active,
        "is_verified": current_user.is_verified,
        "created_at": current_user.created_at,
    }    