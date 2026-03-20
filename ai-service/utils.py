"""
AI utility functions for the chat service.
Handles Groq/OpenAI API calls and mock responses.
Provider is switched via config.USE_GROQ — no changes needed here.
"""

from openai import OpenAI

from config import (
    USE_GROQ,
    GROQ_BASE_URL,
    MODEL_NAME,
    FALLBACK_MODEL,
    SYSTEM_PROMPT,
    get_model_name,
    get_api_key,
    has_valid_config,
)


def get_client() -> OpenAI:
    """
    Returns an OpenAI-compatible client configured for the active provider.
    Switching providers = change USE_GROQ in config.py (one line).
    """
    api_key = get_api_key()
    if not api_key:
        raise ValueError("No API key configured. Set GROQ_API_KEY or OPENAI_API_KEY.")

    if USE_GROQ:
        return OpenAI(
            api_key=api_key,
            base_url=GROQ_BASE_URL,
        )
    # OpenAI (default base_url)
    return OpenAI(api_key=api_key)


def get_ai_response(message, context=[]):
    """
    Get a response from the active AI provider (Groq or OpenAI).
    Falls back to mock response if no API key is set.

    Args:
        message: The user's input message.
        context: Optional list of previous messages for conversation continuity.
                 Each item: {"role": "user"|"assistant", "content": "..."}

    Returns:
        The AI's response as a string.
    """
    context = context or []

    if not has_valid_config():
        return _get_mock_response(message)

    try:
        client = get_client()

        # Build messages: system -> context -> user
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        for msg in context:
            if isinstance(msg, dict) and "role" in msg and "content" in msg:
                messages.append({"role": msg["role"], "content": str(msg["content"])})
        messages.append({"role": "user", "content": message})

        primary_model = get_model_name()
        print(f"[AI SERVICE] Using model: {primary_model}")

        try:
            response = client.chat.completions.create(
                model=primary_model,
                messages=messages,
                max_tokens=500,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            error_text = str(e)

            # If Groq reports the model is invalid/decommissioned, retry once with fallback.
            if USE_GROQ and _is_decommissioned_model_error(error_text):
                print(
                    "[AI SERVICE] Primary model failed, switching to fallback model..."
                )
                print(f"[AI SERVICE] Fallback model: {FALLBACK_MODEL}")

                response = client.chat.completions.create(
                    model=FALLBACK_MODEL,
                    messages=messages,
                    max_tokens=500,
                )
                return response.choices[0].message.content.strip()

            return _format_error(error_text)

    except ValueError as e:
        # Config/API key errors — return clean message
        return _format_error(str(e))
    except Exception as e:
        return _format_error(str(e))


def _is_decommissioned_model_error(error_text: str) -> bool:
    """
    Beginner-friendly heuristic for detecting decommissioned/invalid model errors.
    We keep it conservative: only retry when we are fairly sure it's a model issue.
    """
    text = (error_text or "").lower()
    return any(
        marker in text
        for marker in [
            "decommissioned",
            "no longer supported",
            "invalid model",
            "invalid_request_error",
            "not supported",
        ]
    )


def _format_error(error_msg: str) -> str:
    """
    Return a clean, JSON-friendly error message.
    Avoids crashing and keeps responses parseable.
    """
    return f"I encountered an error: {error_msg}. Please try again."


def _get_mock_response(message: str) -> str:
    """
    Generate a mock response when no API key is available.
    Useful for development without API costs.
    """
    message_lower = message.lower()

    if "hello" in message_lower or "hi" in message_lower:
        return "Hello! I'm a helpful AI tutor. How can I assist you today?"
    if "help" in message_lower:
        return "I'm here to help! Ask me anything — I explain clearly in simple terms with examples."
    if "bye" in message_lower or "goodbye" in message_lower:
        return "Goodbye! Feel free to come back anytime."
    if "?" in message:
        return (
            f"That's a great question! Based on what you asked, I would suggest "
            f"researching further. Set GROQ_API_KEY or OPENAI_API_KEY for real AI responses."
        )

    return (
        f"I understand: '{message}'. "
        f"Set GROQ_API_KEY (or OPENAI_API_KEY) in .env for full AI responses."
    )
