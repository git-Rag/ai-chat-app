"""
AI Service - FastAPI server that handles chat queries.
Runs on port 8000 by default.
Uses Groq (or OpenAI) via config — switch with USE_GROQ in config.py.
"""

import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from utils import get_ai_response

# Ensure .env is loaded (config.py also loads it on import)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

app = FastAPI(
    title="AI Chat Service",
    description="AI-powered chat endpoint (Groq/OpenAI)",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------------------------------------------------------
# Request / Response models
# -----------------------------------------------------------------------------
class QueryRequest(BaseModel):
    """Expected JSON body for POST /ai/query"""
    message: str = Field(..., min_length=1, description="User message")
    context: list[dict] | None = Field(default=None, description="Optional chat history for continuity")


class QueryResponse(BaseModel):
    """Response structure for POST /ai/query"""
    success: bool
    response: str


# -----------------------------------------------------------------------------
# Routes
# -----------------------------------------------------------------------------
@app.get("/")
def health_check():
    """Health check — verifies service is running."""
    return {"status": "ok", "service": "ai-chat-service"}


@app.post("/ai/query", response_model=QueryResponse)
def handle_query(request: QueryRequest):
    """
    Main AI endpoint.

    Request body:
        { "message": "Explain AI", "context": [] }  // context optional

    Response:
        { "response": "AI answer..." }

    Example test (curl):
        curl -X POST http://localhost:8000/ai/query \\
             -H "Content-Type: application/json" \\
             -d '{"message": "Explain AI in one sentence"}'
    """
    try:
        message = request.message.strip()
        if not message:
            raise HTTPException(status_code=400, detail="Message cannot be empty")

        context = request.context or []
        ai_response = get_ai_response(message, context=context)

        return QueryResponse(success=True, response=ai_response)

    except HTTPException:
        raise
    except Exception as e:
        # Clean JSON-friendly error — avoid leaking internals
        detail = str(e) if str(e) else "An unexpected error occurred"
        raise HTTPException(status_code=500, detail=detail)


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("AI_SERVICE_PORT", 8000))
    print(f"Starting AI service on http://localhost:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port)
