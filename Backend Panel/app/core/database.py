from pymongo import AsyncMongoClient

from app.core.config import settings


client = AsyncMongoClient(
    settings.mongodb_uri,
    serverSelectionTimeoutMS=10000,
)

database = client[settings.database_name]


async def connect_to_mongodb():
    await client.admin.command("ping")
    print("MongoDB connection successful!")


async def close_mongodb_connection():
    await client.close()