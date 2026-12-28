from fastapi import FastAPI

app = FastAPI(title="JARVIS AI")

@app.get("/")
def home():
    return {
        "assistant": "JARVIS",
        "status": "ONLINE",
        "message": "At your service."
    }
