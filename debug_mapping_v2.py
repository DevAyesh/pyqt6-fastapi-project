import sys
import os
from datetime import datetime, date

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.models.candidate import CandidateDB
from shared.schemas.candidate_schema import CandidateResponse
from backend.models.user import PyObjectId
from bson import ObjectId
from pydantic import ValidationError

# Simulate a record from MongoDB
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

print("=== DEBUG START ===")
try:
    print("Creating CandidateDB...")
    db_obj = CandidateDB(**mongo_doc)
    print("SUCCESS: CandidateDB created.")
except ValidationError as e:
    print("FAILURE: CandidateDB validation error:")
    for error in e.errors():
        print(f" - Field: {error.get('loc')} -> {error.get('msg')}")
    sys.exit(1)
except Exception as e:
    print(f"FAILURE: CandidateDB unexpected error: {e}")
    sys.exit(1)

try:
    print("Creating CandidateResponse...")
    resp = CandidateResponse.model_validate(db_obj)
    print("SUCCESS: CandidateResponse created.")
except ValidationError as e:
    print("FAILURE: CandidateResponse validation error:")
    for error in e.errors():
        print(f" - Field: {error.get('loc')} -> {error.get('msg')}")
except Exception as e:
    print(f"FAILURE: CandidateResponse unexpected error: {e}")

print("=== DEBUG END ===")
