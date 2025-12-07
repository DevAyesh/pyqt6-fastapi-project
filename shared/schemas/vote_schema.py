from pydantic import BaseModel, Field, field_validator
from typing import Dict, Optional

class VoteSubmit(BaseModel):
    # Mapping of Rank (1, 2, 3) to Candidate ID
    preferences: Dict[int, str]

    @field_validator('preferences')
    @classmethod
    def validate_preferences(cls, v):
        if not v:
            raise ValueError("Preferences cannot be empty")
        if len(v) > 3:
            raise ValueError("Maximum 3 preferences allowed")
        # Ensure ranks are 1, 2, 3
        for rank in v.keys():
            if rank not in [1, 2, 3]:
                raise ValueError("Ranks must be 1, 2, or 3")
        return v
