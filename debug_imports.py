import sys
import os

print(f"Executable: {sys.executable}")
print(f"CWD: {os.getcwd()}")
print("Sys Path:")
for p in sys.path:
    print(f" - {p}")

try:
    import pydantic_settings
    print(f"pydantic_settings found at: {pydantic_settings.__file__}")
except ImportError as e:
    print(f"Error importing pydantic_settings: {e}")

try:
    from backend.core.config import get_settings
    print("Successfully imported settings from backend.core.config")
except ImportError as e:
    print(f"Error importing backend.core.config: {e}")
except Exception as e:
    print(f"Other error importing backend.core.config: {e}")
