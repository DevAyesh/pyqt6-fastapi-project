from backend.models.user import PyObjectId
from shared.schemas.candidate_schema import CandidateCreate
from pydantic import Field, ConfigDict
from bson import ObjectId
from datetime import datetime

class CandidateDB(CandidateCreate):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    submission_date: datetime = Field(default_factory=datetime.utcnow)
    
    # Store file paths for validation docs
    candidate_photo: str = ""
    form_a_path: str = ""
    asset_declaration_path: str = ""
    mp_status_proof_path: str = ""
    
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str}
    )
