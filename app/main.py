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
