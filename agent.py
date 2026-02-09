import requests
import json
import time

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "phi3"



class EmotionAgent:
    def __init__(self):
        self.last_emotion = None
        self.history = []

    def observe(self):
        return input("\nYou: ")

    def think(self, message):
        prompt = prompt = f"""
                            You are a classifier, not a chatbot.

                            TASK:
                            Classify the user's emotion.

                            ALLOWED OUTPUT (choose exactly ONE):
                            - happy
                            - sad
                            - angry
                            - stressed
                            - neutral

                            RULES:
                            - Output ONE word only
                            - No explanations
                            - No punctuation
                            - No extra text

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
        if emotion not in allowed:
            emotion = "neutral"

        return emotion


    def decide(self, emotion):
        self.last_emotion = emotion

        responses = {
            "happy": "That’s nice to hear 😊 What made you feel that way?",
            "sad": "I’m sorry you’re feeling this way. Want to talk about it?",
            "angry": "That sounds frustrating. What happened?",
            "stressed": "That sounds heavy. Take a breath—tell me more.",
            "neutral": "Got it. What’s on your mind?"
        }

        return emotion#responses.get(emotion, "I’m here. Tell me more.")

    def act(self, response):
        time.sleep(1)
        print(f"Agent: {response}")

    def run(self):
        print("🤖 Emotion Agent (Ollama powered). Type 'exit' to quit.")
        while True:
            message = self.observe()
            if message.lower() == "exit":
                break

            emotion = self.think(message)
            response = self.decide(emotion)
            self.act(response)


if __name__ == "__main__":
    EmotionAgent().run()
