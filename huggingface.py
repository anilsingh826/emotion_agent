

import requests
import os

HF_TOKEN = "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"  # export HF_TOKEN=xxxxx

MODEL = "cardiffnlp/twitter-roberta-base-emotion"
URL = f"https://router.huggingface.co/hf-inference/models/{MODEL}"

HEADERS = {
    "Authorization": f"Bearer {HF_TOKEN}",
    "Content-Type": "application/json"
}

def analyze_emotion(text: str):
    payload = {
        "inputs": text
    }

    response = requests.post(URL, headers=HEADERS, json=payload)

    # 🔴 important: log error clearly
    if response.status_code != 200:
        raise Exception(f"HF Error {response.status_code}: {response.text}")

    result = response.json()

    # HF returns: List[List[{label, score}]]
    emotions = result[0]

    top = max(emotions, key=lambda x: x["score"])

    return {
        "emotion": top["label"],
        "confidence": round(top["score"], 3)
    }
