from app.models.organization import Organization
from app.schemas.organization import CreateOrganizationRequest


async def create_organization(
    data: CreateOrganizationRequest,
    owner_user_id: str,
):
    existing_organization = await Organization.find_one(
        Organization.slug == data.slug
    )

    if existing_organization:
        raise ValueError("Organization slug already exists")

    organization = Organization(
        name=data.name,
        slug=data.slug,
        owner_user_id=owner_user_id,
    )

    await organization.insert()

    return {
        "message": "Organization created successfully",
        "organization": {
            "id": str(organization.id),
            "name": organization.name,
            "slug": organization.slug,
            "owner_user_id": organization.owner_user_id,
        },
    }