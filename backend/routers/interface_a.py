from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from backend.routers.deps import get_current_active_user
from backend.models.user import UserDB
from backend.security.rbac import Role
from shared.schemas.candidate_schema import CandidateCreate, CandidateResponse
from backend.services import candidate_service

router = APIRouter()

def check_registrar_role(user: UserDB):
    if user.role not in [Role.ADMIN, Role.REGISTRAR]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Operation not permitted"
        )

@router.post("/candidates", response_model=CandidateResponse, status_code=status.HTTP_201_CREATED)
async def create_candidate(
    candidate: CandidateCreate,
    current_user: UserDB = Depends(get_current_active_user)
):
    check_registrar_role(current_user)
    try:
        cand_id = await candidate_service.create_candidate(candidate)
        # Construct response
        # In real scenario we might fetch it back, but let's just return what we have + ID
        response = candidate.model_dump()
        response["id"] = cand_id
        return response
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
