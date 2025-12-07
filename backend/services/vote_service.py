from backend.models.database import get_database
from backend.models.vote import VoteDB
from backend.security.crypto import crypto_manager
from shared.schemas.vote_schema import VoteSubmit
from typing import Dict, Any, List

async def submit_vote(vote_data: VoteSubmit):
    db = await get_database()
    
    # Encrypt preferences
    # We encrypt the whole preferences dict
    encrypted_token = crypto_manager.encrypt_data(vote_data.preferences)
    
    vote = VoteDB(encrypted_preferences=encrypted_token)
    
    result = await db.votes.insert_one(vote.model_dump(by_alias=True, exclude={"id"}))
    return result.inserted_id

async def get_results_tally():
    db = await get_database()
    
    votes_cursor = db.votes.find({})
    
    tally = {} # CandidateID -> {1: count, 2: count, 3: count}
    
    async for vote_doc in votes_cursor:
        try:
            vote = VoteDB(**vote_doc)
            preferences = crypto_manager.decrypt_data(vote.encrypted_preferences)
            
            # Tally
            for rank_str, candidate_id in preferences.items():
                rank = int(rank_str)
                if candidate_id not in tally:
                    tally[candidate_id] = {1: 0, 2: 0, 3: 0}
                tally[candidate_id][rank] += 1
                
        except Exception as e:
            # Log error decrypting vote -> In production logging
            print(f"Error decrypting vote {vote_doc.get('_id')}: {e}")
            continue
            
    return tally
