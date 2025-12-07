from backend.models.database import get_database
from backend.models.user import UserDB
from backend.security.auth import get_password_hash, verify_password, create_access_token, create_refresh_token
from backend.security.rbac import Role
from backend.core.config import get_settings
from bson import ObjectId

settings = get_settings()

async def authenticate_user(username: str, password: str):
    db = await get_database()
    user_doc = await db.users.find_one({"username": username, "disabled": False})
    if not user_doc:
        return False
    
    # In a real app we would use user_doc models, but for auth speed raw dict is fine provided we mapped it
    # But let's be safe
    try:
        user = UserDB(**user_doc)
    except Exception:
        return False
        
    if not verify_password(password, user.hashed_password):
        return False
        
    return user

async def create_user_service(username: str, password: str, role: Role):
    db = await get_database()
    # Check if exists
    existing = await db.users.find_one({"username": username})
    if existing:
        raise ValueError("User already exists")
    
    hashed = get_password_hash(password)
    user = UserDB(username=username, hashed_password=hashed, role=role)
    result = await db.users.insert_one(user.model_dump(by_alias=True, exclude={"id"}))
    return result.inserted_id
