import os
from dotenv import load_dotenv

# The override=True rule forces Python to update its memory with your new key
load_dotenv(override=True)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("[CRITICAL]: OPENAI_API_KEY is missing from your system files.")