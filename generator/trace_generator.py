import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

class TraceGenerator:
    def __init__(self):
        self.api_key = os.getenv("NVIDIA_API_KEY")
        self.invoke_url = "https://integrate.api.nvidia.com/v1/chat/completions"
        self.model = "qwen/qwen3.5-122b-a10b"

    def generate_trace(self, prompt: str) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Accept": "application/json"
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": "You are an expert engineer. Output your exact, detailed, step-by-step reasoning trace before arriving at the final answer. Provide logical steps showing planning, problem decomposition, tool choices (imagined), decision rationale, and verification."
                },
                {"role": "user", "content": prompt}
            ],
            "max_tokens": 4096,
            "temperature": 0.60,
            "top_p": 0.95,
            "stream": False,
        }

        try:
            response = requests.post(self.invoke_url, headers=headers, json=payload)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
        except Exception as e:
            print(f"Error generating trace: {e}")
            return ""

if __name__ == "__main__":
    generator = TraceGenerator()
    trace = generator.generate_trace("Solve the problem: How many prime numbers are there between 10 and 50?")
    print(trace)
