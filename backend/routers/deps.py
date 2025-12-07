from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from pydantic import ValidationError
from backend.core.config import get_settings
from backend.models.user import UserDB
from backend.services.auth_service import authenticate_user
from backend.models.database import get_database
from backend.security.auth import decode_token
from shared.schemas.auth_schema import TokenData

settings = get_settings()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/token")

async def get_current_user(token: str = Depends(oauth2_scheme)) -> UserDB:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    payload = decode_token(token)
    if payload is None:
        raise credentials_exception
    
    username: str = payload.get("sub")
    if username is None:
        raise credentials_exception
        
    token_data = TokenData(username=username, role=payload.get("role"))
    
    db = await get_database()
    user_doc = await db.users.find_one({"username": token_data.username})
    if user_doc is None:
        raise credentials_exception
    
    return UserDB(**user_doc)

async def get_current_active_user(current_user: UserDB = Depends(get_current_user)) -> UserDB:
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user
