from beanie import init_beanie
from pymongo import AsyncMongoClient


from app.core.config import settings
from app.models import User, Organization, Invitation


client = AsyncMongoClient(
    settings.mongodb_uri,
    serverSelectionTimeoutMS=10000,
)

database = client[settings.database_name]


async def connect_to_mongodb():
    await client.admin.command("ping")

    await init_beanie(
        database=database,
        document_models=[User, Organization, Invitation],
    )

    print("MongoDB connected and Beanie initialized!")


async def close_mongodb_connection():
    await client.close()