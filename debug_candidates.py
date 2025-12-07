import asyncio
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from backend.services.candidate_service import list_candidates
from backend.models.database import db

async def run_debug():
    print("Attempting to list candidates...")
    try:
        candidates = await list_candidates()
        print(f"Successfully retrieved {len(candidates)} candidates.")
        for c in candidates:
            print(c)
    except Exception as e:
        print(f"CRASHED: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(run_debug())
