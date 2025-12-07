from pydantic import BaseModel, Field, EmailStr, field_validator, ConfigDict
from datetime import date
from typing import Optional, List
from enum import Enum

class Gender(str, Enum):
    MALE = "MALE"
    FEMALE = "FEMALE"
    OTHER = "OTHER"

class NominationType(str, Enum):
    PARTY = "PARTY"
    INDEPENDENT = "INDEPENDENT"

class CandidateCreate(BaseModel):
    full_name: str = Field(..., min_length=1)
    ballot_name: str = Field(..., description="Name to appear on the record")
    date_of_birth: date
    nic: str = Field(..., min_length=10, max_length=12)
    gender: Gender
    address: str
    mailing_address: Optional[str] = None
    contact_number: str
    email: EmailStr
    
    # Electoral Qualification
    is_registered_voter: bool = Field(..., description="Confirm candidate is a registered voter")
    electoral_district: Optional[str] = None
    polling_division: Optional[str] = None
    gn_division: Optional[str] = None
    registration_number: Optional[str] = None
    
    nomination_type: NominationType
    
    # Party
    party_name: Optional[str] = None
    party_secretary_name: Optional[str] = None
    
    # Independent
    nominator_nic: Optional[str] = None

    @field_validator('date_of_birth')
    @classmethod
    def validate_age(cls, v: date) -> date:
        today = date.today()
        age = today.year - v.year - ((today.month, today.day) < (v.month, v.day))
        if age < 30:
            raise ValueError('Candidate must be at least 30 years old')
        return v

from typing import Annotated, Any
from pydantic import BeforeValidator

def stringify(v: Any) -> str:
    return str(v)

class CandidateResponse(CandidateCreate):
    id: Annotated[str, BeforeValidator(stringify)]
    candidate_photo_url: Optional[str] = None
    
    model_config = ConfigDict(from_attributes=True)
