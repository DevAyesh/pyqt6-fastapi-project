from fastapi import APIRouter, Depends, HTTPException, status
from backend.routers.deps import get_current_active_user
from backend.models.user import UserDB
from backend.security.rbac import Role
from backend.services import vote_service

router = APIRouter()

def check_commissioner_role(user: UserDB):
    if user.role not in [Role.ADMIN, Role.COMMISSIONER]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Operation not permitted"
        )

@router.get("/results")
async def get_results(
    current_user: UserDB = Depends(get_current_active_user)
):
    check_commissioner_role(current_user)
    results = await vote_service.get_results_tally()
    return results
