from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# CORS Configuration
# STRICT: Only allow specific origins in production
origins = [
    "https://localhost",
    "http://localhost",
    "http://127.0.0.1",
    # Add client origins here
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "ok", "project": settings.PROJECT_NAME}

from backend.routers import auth, interface_a, interface_b, interface_c

app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["auth"])
app.include_router(interface_a.router, prefix=f"{settings.API_V1_STR}/interface_a", tags=["interface_a"])
app.include_router(interface_b.router, prefix=f"{settings.API_V1_STR}/interface_b", tags=["interface_b"])
app.include_router(interface_c.router, prefix=f"{settings.API_V1_STR}/interface_c", tags=["interface_c"])

