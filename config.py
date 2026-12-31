import os
from dotenv import load_dotenv

# Load local environment variables
load_dotenv()

# Get API key from Streamlit Secrets or local .env
try:
    import streamlit as st
    GEMINI_API_KEY = st.secrets.get(
        "GEMINI_API_KEY",
        os.getenv("GEMINI_API_KEY")
    )
except Exception:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Check whether API key exists
if not GEMINI_API_KEY:
    raise ValueError("Gemini API key not found. Check your configuration.")