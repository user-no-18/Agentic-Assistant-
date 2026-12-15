import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_FALLBACK_KEY = os.getenv("GROQ_FALLBACK_KEY")
GROQ_CHAT_MODEL = os.getenv("GROQ_CHAT_MODEL", "qwen/qwen3.8-27b")
GROQ_API_URL = os.getenv(
    "GROQ_API_URL",
    "https://api.groq.com/openai/v1/chat/completions",
)
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_CHAT_MODEL = os.getenv("GEMINI_CHAT_MODEL", "gemini-3.8-flash")

CONTEST_SERVICE_BASE_URL = os.getenv("CONTEST_SERVICE_BASE_URL", "http://localhost:4000").rstrip("/")
CONTEST_SERVICE_TIMEOUT_SECONDS = float(os.getenv("CONTEST_SERVICE_TIMEOUT_SECONDS", "30.0"))
SESSION_TTL_SECONDS = int(os.getenv("SESSION_TTL_SECONDS", "3600"))
DAILY_CHAT_LIMIT = int(os.getenv("DAILY_CHAT_LIMIT", "4"))
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
DISABLE_DOCS = os.getenv("DISABLE_DOCS", "false").lower() in {"1", "true", "yes"}