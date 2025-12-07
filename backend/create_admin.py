import asyncio
import sys
import os

# Add project root to sys.path so we can import 'backend'
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.models.database import db
from backend.services.auth_service import create_user_service
from backend.security.rbac import Role
from backend.core.config import get_settings

async def create_admin():
    settings = get_settings()
    # Initialize DB connection (since standalone script doesn't use the app event loop by default)
    # The services usually rely on 'get_database' which initializes 'db.client' if needed.
    
    print(f"Creating Admin User in {settings.DB_NAME}...")
    
    try:
        user_id = await create_user_service(
            username="admin", 
            password="admin", # CHANGE THIS IN PRODUCTION
            role=Role.ADMIN
        )
        print(f"Success! Admin user created with ID: {user_id}")
        print("Username: admin")
        print("Password: admin")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected Error: {e}")

if __name__ == "__main__":
    asyncio.run(create_admin())
