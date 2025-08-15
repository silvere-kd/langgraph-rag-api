# backend/app/domain/llm/openai_chat.py
import httpx
from backend.app.domain.llm.base import LLMClient

class OpenAIChatClient(LLMClient):
    def __init__(self, model: str, api_key: str):
        self.model = model
        self.api_key = api_key

    async def complete(self, prompt: str) -> str:
        headers = {"Authorization": f"Bearer {self.api_key}"}
        body = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.2,
        }
        async with httpx.AsyncClient(timeout=120, headers=headers) as client:
            resp = await client.post("https://api.openai.com/v1/chat/completions", json=body)
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"].strip()
