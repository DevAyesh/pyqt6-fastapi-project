import sys
import os

# Ensure the project root is in sys.path
# This file is in root, so current dir is root
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import uvicorn

# Import app directly to verify imports BEFORE starting uvicorn
try:
    from backend.main import app
    print("Successfully imported backend.main:app")
except ImportError as e:
    print(f"Failed to import backend.main:app: {e}")
    sys.exit(1)

if __name__ == "__main__":
    print("Starting Uvicorn programmatically...")
    # reload=False to avoid subprocess spawning issues
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)
