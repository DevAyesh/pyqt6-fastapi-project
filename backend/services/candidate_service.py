from backend.models.database import get_database
from backend.models.candidate import CandidateDB
from shared.schemas.candidate_schema import CandidateCreate
from typing import List

async def create_candidate(candidate_in: CandidateCreate) -> str:
    db = await get_database()
    
    # Unique NIC check
    existing = await db.candidates.find_one({"nic": candidate_in.nic})
    if existing:
        raise ValueError(f"Candidate with NIC {candidate_in.nic} already exists.")
        
    candidate = CandidateDB(**candidate_in.model_dump())
    
    # Serialize for MongoDB (convert date->datetime, Enum->str)
    candidate_dict = candidate.model_dump(by_alias=True, exclude={"id"})
    
    # Helper to sanitize dict
    from datetime import datetime, date
    from enum import Enum
    
    for key, value in candidate_dict.items():
        if isinstance(value, date) and not isinstance(value, datetime):
            candidate_dict[key] = datetime.combine(value, datetime.min.time())
        elif isinstance(value, Enum):
            candidate_dict[key] = value.value
            
    result = await db.candidates.insert_one(candidate_dict)
    return str(result.inserted_id)

async def list_candidates() -> List[CandidateDB]:
    db = await get_database()
    candidates = []
    async for doc in db.candidates.find():
        candidates.append(CandidateDB(**doc))
    return candidates
