import os
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
DAILY_LIMIT = int(os.getenv("DAILY_INVESTIGATION_LIMIT", "3"))
MAX_RESULTS = int(os.getenv("MAX_SEARCH_RESULTS", "6"))
