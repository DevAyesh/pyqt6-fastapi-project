from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from backend.models.user import PyObjectId
from bson import ObjectId

class VoteDB(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    # Store encrypted preferences string
    encrypted_preferences: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str}
    )
