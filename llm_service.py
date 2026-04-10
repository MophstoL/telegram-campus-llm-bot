import requests
import os
from dotenv import load_dotenv

load_dotenv()

class ChatGPT:
    def __init__(self):
        self.api_key = os.getenv("CHATGPT_API_KEY")
        self.base_url = os.getenv("CHATGPT_BASE_URL")
        self.model = os.getenv("CHATGPT_MODEL")
        self.api_ver = os.getenv("CHATGPT_API_VER")

        self.url = f"{self.base_url}/deployments/{self.model}/chat/completions?api-version={self.api_ver}"
        self.headers = {
            "accept": "application/json",
            "Content-Type": "application/json",
            "api-key": self.api_key,
        }

        self.system_message = (
            "You are a helpful university campus assistant. "
            "Answer friendly, clear, simple, and useful."
        )

    def submit(self, user_message: str):
        messages = [
            {"role": "system", "content": self.system_message},
            {"role": "user", "content": user_message},
        ]
        payload = {
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 400,
            "top_p": 1,
            "stream": False
        }

        try:
            response = requests.post(self.url, json=payload, headers=self.headers, timeout=15)
            if response.status_code == 200:
                return response.json()['choices'][0]['message']['content']
            else:
                return f"LLM Error {response.status_code}: {response.text[:100]}"
        except Exception as e:
            return f"Connection Error: {str(e)}"