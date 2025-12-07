import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from backend.core.config import get_settings
from backend.models.database import db

async def init_db():
    settings = get_settings()
    print(f"Connecting to MongoDB at {settings.MONGO_URL}...")
    print(f"Target Database: {settings.DB_NAME}")
    
    client = AsyncIOMotorClient(settings.MONGO_URL)
    database = client[settings.DB_NAME]
    
    # 1. Users Collection
    print("Initializing 'users' collection...")
    # Create unique index on username
    await database.users.create_index("username", unique=True)
    print(" - Created unique index on 'username'")

    # 2. Candidates Collection
    print("Initializing 'candidates' collection...")
    # Create unique index on NIC
    await database.candidates.create_index("nic", unique=True)
    print(" - Created unique index on 'nic'")
    
    # 3. Votes Collection
    print("Initializing 'votes' collection...")
    # Create index on timestamp (optional but good for sorting)
    await database.votes.create_index("timestamp")
    print(" - Created index on 'timestamp'")

    print("\nDatabase initialization complete!")
    print(f"Created/Verified collections in '{settings.DB_NAME}':")
    print(" - users")
    print(" - candidates")
    print(" - votes")

if __name__ == "__main__":
    asyncio.run(init_db())
