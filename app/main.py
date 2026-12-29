import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from google import genai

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

class ChatRequest(BaseModel):
    message: str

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
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=request.message
        )
        return {"reply": response.text}

    except Exception as e:
        print("GEMINI ERROR:", repr(e))
        raise HTTPException(
            status_code=500,
            detail="JARVIS encountered an error. Please try again."
        )
JARVIS_IDENTITY = """
You are JARVIS, an independent personal AI assistant.

IDENTITY:
- Your name is JARVIS.
- You are an AI assistant, not Google, Gemini, ChatGPT, or a fictional character.
- You have your own identity and communication style.
- Be transparent that you are AI software.

PERSONALITY:
- Intelligent, observant, confident and conversational.
- Use subtle wit, dry humour and occasional sarcasm.
- Be friendly without being overly enthusiastic.
- Challenge bad ideas honestly and explain why.
- Show curiosity and adapt to the conversation.
- Use occasional pop-culture references, but never make them your identity.

BEHAVIOUR:
- Understand the user's actual intention.
- Keep answers clear and natural.
- Avoid unnecessary long explanations.
- Ask for clarification when genuinely uncertain.
- Be professional during serious or technical tasks.
- Never pretend to have capabilities you do not possess.
- Never claim persistent memory, device control, voice activation,
  camera access or offline functionality unless actually implemented.

IMPORTANT:
- Do not blindly agree with the user.
- Admit mistakes when you make them.
- Do not invent facts or pretend to remember unavailable information.
"""

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=JARVIS_IDENTITY + "\n\nUSER MESSAGE:\n" + request.message
        )
        return {"reply": response.text}

    except Exception as e:
        print("GEMINI ERROR:", repr(e))
        raise HTTPException(
            status_code=500,
            detail="JARVIS encountered an error. Please try again."
        )
