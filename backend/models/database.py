from motor.motor_asyncio import AsyncIOMotorClient
from backend.core.config import get_settings

settings = get_settings()

class Database:
    client: AsyncIOMotorClient = None

db = Database()

async def get_db_client():
    if db.client is None:
        db.client = AsyncIOMotorClient(settings.MONGO_URL)
    return db.client

async def get_database():
    client = await get_db_client()
    return client[settings.DB_NAME]
