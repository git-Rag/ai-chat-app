"""
Configuration layer for the AI service.
Switch between Groq and OpenAI by changing USE_GROQ.
All provider-specific settings live here — one place to modify.
"""

import os

# Load .env early so config reads correct values
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


# -----------------------------------------------------------------------------
# Provider selection
# -----------------------------------------------------------------------------
# Set to True to use Groq, False to use OpenAI
USE_GROQ = os.getenv("USE_GROQ", "true").lower() in ("true", "1", "yes")

# -----------------------------------------------------------------------------
# Model configuration
# -----------------------------------------------------------------------------
# Groq: llama-3.1-8b-instant (default), llama-3.3-70b-versatile, openai/gpt-oss-20b
# OpenAI: gpt-3.5-turbo, gpt-4, etc.
DEFAULT_GROQ_MODEL = "llama-3.1-8b-instant"
DEFAULT_OPENAI_MODEL = "gpt-3.5-turbo"

# Primary model (configurable)
MODEL_NAME = os.getenv("MODEL_NAME") or (
    DEFAULT_GROQ_MODEL if USE_GROQ else DEFAULT_OPENAI_MODEL
)

# Fallback model (configurable; used on decommissioned/invalid model errors)
FALLBACK_MODEL = os.getenv("FALLBACK_MODEL") or DEFAULT_GROQ_MODEL

# -----------------------------------------------------------------------------
# API keys (never log these)
# -----------------------------------------------------------------------------
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()

# -----------------------------------------------------------------------------
# Groq settings
# -----------------------------------------------------------------------------
GROQ_BASE_URL = "https://api.groq.com/openai/v1"

# -----------------------------------------------------------------------------
# System prompt
# -----------------------------------------------------------------------------
SYSTEM_PROMPT = (
    "You are a helpful AI tutor. "
    "Explain clearly in simple terms with examples."
)


def get_api_key() -> str | None:
    """Return the API key for the active provider."""
    if USE_GROQ:
        return GROQ_API_KEY if GROQ_API_KEY else None
    return OPENAI_API_KEY if OPENAI_API_KEY else None


def has_valid_config() -> bool:
    """Check if we have a valid API key for the selected provider."""
    return bool(get_api_key())


def get_model_name() -> str:
    """Helper for beginner-friendly model selection."""
    return MODEL_NAME
