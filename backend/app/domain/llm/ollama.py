# backend/app/domain/llm/ollama.py

import httpx
from backend.app.domain.llm.base import LLMClient

class OllamaClient(LLMClient):
    def __init__(self, model: str, base_url: str):
        self.model = model
        self.base_url = base_url

    async def complete(self, prompt: str) -> str:
        async with httpx.AsyncClient(timeout=120) as client:
            resp = await client.post(
                f"{self.base_url}/api/generate",
                json={"model": self.model, "prompt": prompt, "stream": False}
            )
            resp.raise_for_status()
            data = resp.json()
            return data.get("response", "")
