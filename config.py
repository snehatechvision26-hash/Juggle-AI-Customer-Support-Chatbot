import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Check whether API key exists
if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found. Check your .env file.")