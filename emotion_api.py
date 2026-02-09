from fastapi import FastAPI
from pydantic import BaseModel
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"

app = FastAPI(title="Emotion Detection API")


class EmotionRequest(BaseModel):
    message: str


class EmotionResponse(BaseModel):
    emotion: str


def analyze_emotion(message: str) -> str:
    prompt = f"""
You are a classifier, not a chatbot.

TASK:
Classify the user's emotion.

ALLOWED OUTPUT (choose exactly ONE):
happy
sad
angry
stressed
neutral

RULES:
- Output ONE word only
- No explanation
- No punctuation

User message:
\"\"\"{message}\"\"\"

Output:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.0
            }
        },
        timeout=180
    )

    emotion = response.json()["response"].strip().lower()

    allowed = {"happy", "sad", "angry", "stressed", "neutral"}
    return emotion if emotion in allowed else "neutral"


@app.post("/emotion", response_model=EmotionResponse)
def get_emotion(request: EmotionRequest):
    emotion = analyze_emotion(request.message)
    return {"emotion": emotion}
