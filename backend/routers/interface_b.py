from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from backend.routers.deps import get_current_active_user
from backend.models.user import UserDB
from backend.security.rbac import Role
from shared.schemas.candidate_schema import CandidateResponse
from shared.schemas.vote_schema import VoteSubmit
from backend.services import candidate_service, vote_service

router = APIRouter()

def check_voter_role(user: UserDB):
    # Depending on requirements, maybe only VOTER can vote, or anyone. Assuming VOTER role.
    # But usually voters are generated on the fly or pre-registered.
    # For this POC, we allow ADMIN/VOTER.
    if user.role not in [Role.ADMIN, Role.VOTER]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Operation not permitted"
        )

@router.get("/candidates", response_model=List[CandidateResponse])
async def get_candidates(
    current_user: UserDB = Depends(get_current_active_user)
):
    # All authenticated users can see candidates
    candidates = await candidate_service.list_candidates()
    return candidates

@router.post("/vote", status_code=status.HTTP_201_CREATED)
async def submit_vote(
    vote: VoteSubmit,
    current_user: UserDB = Depends(get_current_active_user)
):
    check_voter_role(current_user)
    try:
        await vote_service.submit_vote(vote)
        return {"status": "success", "message": "Vote submitted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
