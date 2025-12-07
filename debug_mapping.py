import sys
import os
from datetime import datetime, date

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.models.candidate import CandidateDB
from shared.schemas.candidate_schema import CandidateResponse
from backend.models.user import PyObjectId
from bson import ObjectId

# Simulate a record from MongoDB (using datetime for date, string for enum)
mongo_doc = {
    "_id": ObjectId(),
    "full_name": "Test Candidate",
    "ballot_name": "Test Ballot",
    "date_of_birth": datetime(1980, 1, 1), # Mongo returns datetime
    "nic": "1234567890",
    "gender": "MALE",
    "address": "123 Lane",
    "contact_number": "0771234567",
    "email": "test@example.com",
    "is_registered_voter": True,
    "nomination_type": "PARTY",
    "submission_date": datetime.now()
}

print("1. Creating CandidateDB...")
try:
    # populate_by_name=True allows _id to map to id
    db_obj = CandidateDB(**mongo_doc)
    print("CandidateDB created successfully.")
    print(f"ID type: {type(db_obj.id)}")
    print(f"DOB type: {type(db_obj.date_of_birth)}")
except Exception as e:
    print(f"Failed to create CandidateDB: {e}")
    sys.exit(1)

print("\n2. Mapping to CandidateResponse...")
try:
    # FastAPI does essentially this: ResponseModel.model_validate(db_obj)
    resp = CandidateResponse.model_validate(db_obj)
    print("CandidateResponse created successfully.")
    print(resp.model_dump())
except Exception as e:
    print(f"Failed to create CandidateResponse: {e}")
