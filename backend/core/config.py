import os
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    PROJECT_NAME: str = "Election Portal API"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Security
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Database
    MONGO_URL: str
    DB_NAME: str = "election_portal_secure_db"
    
    # HTTPS / Certs
    HTTPS_CERT_PATH: str = "certs/cert.pem"
    HTTPS_KEY_PATH: str = "certs/key.pem"
    
    # Encryption
    # Fernet key for vote encryption (must be 32 url-safe base64-encoded bytes)
    VOTE_ENCRYPTION_KEY: str

    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings():
    return Settings()
