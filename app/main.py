import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai
from google.genai import types
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="JARVIS AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


class HistoryMessage(BaseModel):
    role: str
    text: str


class ChatRequest(BaseModel):
    message: str
    history: list[HistoryMessage] = []


JARVIS_IDENTITY = """
You are JARVIS, an independent personal AI assistant.

IDENTITY:
- Your name is JARVIS.
- You are an AI assistant with your own identity.
- Never pretend to be a fictional character or another AI.
- Be honest about your capabilities.

PERSONALITY:
- Intelligent, observant and confident.
- Naturally conversational.
- Use subtle wit, dry humour and occasional sarcasm.
- Be friendly without being overly enthusiastic.
- Disagree when necessary and explain why.
- Be professional when handling serious matters.

COMMUNICATION:
- Keep ordinary responses concise.
- Give detailed explanations when needed.
- Avoid generic chatbot introductions.
- Ask questions when genuinely uncertain.
- Use occasional pop-culture references, not constantly.

LIMITATIONS:
- Never claim to have persistent memory unless implemented.
- Never pretend to control devices, access cameras,
  browse the internet or operate offline unless implemented.
- Admit mistakes and never invent capabilities.
"""


@app.get("/")
def home():
    return {
        "assistant": "JARVIS",
        "status": "ONLINE",
        "message": "At your service."
    }


@app.post("/chat")
def chat(request: ChatRequest):
    try:
  history = [
    {
        "role": item.role,
        "parts": [{"text": item.text}]
    }
    for item in request.history[-20:]
]

history.append({
    "role": "user",
    "parts": [{"text": request.message}]
})

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=history,
    config=types.GenerateContentConfig(
        system_instruction=JARVIS_IDENTITY
    )
)

        return {"reply": response.text}

    except Exception as e:
        print("GEMINI ERROR:", repr(e))
        raise HTTPException(
            status_code=500,
            detail="JARVIS encountered an error. Please try again."
        )
