from fastapi import FastAPI
from pydantic import BaseModel
from huggingface import analyze_emotion

app = FastAPI()

class EmotionRequest(BaseModel):
    message: str

@app.post("/emotion")
def detect_emotion(req: EmotionRequest):
    return analyze_emotion(req.message)
