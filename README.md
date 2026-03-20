# AI Chat Application

A full-stack AI-powered chat application with clean architecture, built for learning purposes.

## Architecture Overview

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   React (Vite)  │────▶│  Node.js/Express │────▶│ Python/FastAPI  │
│   Port: 5173    │     │   Port: 5000     │     │   Port: 8000    │
│   (Frontend)    │◀────│   (Backend)      │◀────│  (AI Service)   │
└─────────────────┘     └─────────────────┘     └─────────────────┘
        │                        │                        │
        │                        │                        │
   User Interface          API Gateway              OpenAI API
   Chat UI + State         CORS + Routing           (or Mock)
```

## Data Flow

1. **User Input** → User types a message in the chat UI
2. **Frontend** → Sends `POST /api/query` with `{ message }` to the backend
3. **Backend** → Receives request, forwards to AI service at `POST /ai/query`
4. **AI Service** → Processes with OpenAI (or mock), returns `{ response }`
5. **Backend** → Forwards response back to frontend
6. **Frontend** → Displays AI response in chat, updates history

## Project Structure

```
ai-chat-app/
├── client/                 # React frontend (Vite)
│   ├── src/
│   │   ├── components/
│   │   │   ├── ChatBox.jsx
│   │   │   └── ChatBox.css
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
├── server/                 # Node.js backend (Express)
│   ├── routes/
│   │   └── aiRoutes.js
│   ├── controllers/
│   │   └── aiController.js
│   ├── services/
│   │   └── aiService.js
│   ├── models/             # MongoDB schema (optional)
│   │   └── ChatMessage.js
│   ├── config/
│   │   └── db.js
│   └── package.json
├── ai-service/             # Python AI service (FastAPI)
│   ├── main.py
│   ├── utils.py
│   └── requirements.txt
└── README.md
```

## Prerequisites

- **Node.js** (v18+ recommended)
- **Python** (3.9+ recommended)
- **Groq API Key** (optional — app works with mock responses if not provided)

## How to Run (Step-by-Step)

### Step 1: Start the AI Service (Python)

```bash
cd ai-service
pip install -r requirements.txt

# Optional: Set Groq API key (omit for mock mode)
# Windows PowerShell: $env:GROQ_API_KEY="your_key_here"
# Windows CMD: set GROQ_API_KEY=your_key_here
# Linux/Mac: export GROQ_API_KEY=your_key_here

python main.py
```

The AI service will run at **http://localhost:8000**

### Step 2: Start the Backend (Node.js)

Open a **new terminal**:

```bash
cd server
npm install
npm start
```

The backend will run at **http://localhost:5000**

### Step 3: Start the Frontend (React)

Open **another terminal**:

```bash
cd client
npm install
npm run dev
```

The frontend will run at **http://localhost:5173**

### Step 4: Use the App

1. Open http://localhost:5173 in your browser
2. Type a message in the input box
3. Click Send or press Enter
4. Watch the AI response appear in the chat!

## Environment Variables

| Service   | Variable        | Description                          |
|-----------|-----------------|--------------------------------------|
| ai-service | `GROQ_API_KEY`   | Groq API key (get at console.groq.com) |
| ai-service | `USE_GROQ`       | `true` for Groq, `false` for OpenAI (default: true) |
| ai-service | `MODEL_NAME`     | Model override (e.g. llama-3.1-8b-instant) |
| ai-service | `FALLBACK_MODEL` | Fallback model when primary is decommissioned/invalid |
| ai-service | `OPENAI_API_KEY` | OpenAI key (only when USE_GROQ=false) |
| ai-service | `AI_SERVICE_PORT` | Port for FastAPI (default: 8000)     |
| server    | `PORT`          | Port for Express (default: 5000)     |
| server    | `AI_SERVICE_URL` | URL of AI service (default: http://localhost:8000) |

## API Endpoints

### Backend (Express)

- **POST** `/api/query`  
  - Body: `{ "message": "your question" }`  
  - Returns: `{ "response": "AI response" }`

### AI Service (FastAPI)

- **POST** `/ai/query`  
  - Body: `{ "message": "your question" }`  
  - Returns: `{ "success": true, "response": "AI response" }`

## Error Handling

- **Frontend**: Shows error toast/message if API call fails
- **Backend**: Returns 500 with error details if AI service fails
- **AI Service**: Returns mock response if the selected provider key is missing; handles API errors gracefully

## Provider switching (Groq / OpenAI)

The AI service uses a config layer (`ai-service/config.py`) to switch providers:

- **USE_GROQ=true** (default) → Groq API with `base_url=https://api.groq.com/openai/v1`
- **USE_GROQ=false** → OpenAI (default base_url)

Set `GROQ_API_KEY` or `OPENAI_API_KEY` accordingly. Change one flag to switch providers.

## MongoDB (Optional)

The project includes a `models/ChatMessage.js` and `config/db.js` structure for future MongoDB integration. To enable:

1. Install Mongoose: `npm install mongoose` (in server folder)
2. Set `MONGODB_URI` in `.env`
3. Uncomment and wire up the schema in the model files
4. Save messages in the controller when handling queries

## Learning Notes

- **Separation of concerns**: Each service has a single responsibility
- **Environment variables**: Never commit API keys; use `.env` files
- **CORS**: Backend enables CORS so the frontend (different port) can call it
- **Async flow**: All layers use async/await for non-blocking I/O
