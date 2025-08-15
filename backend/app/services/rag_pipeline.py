# backend/app/services/rag_pipeline.py

from typing import List
from backend.app.domain.embeddings.base import Embeddings
from backend.app.domain.vectorstores.base import VectorStore
from backend.app.domain.llm.base import LLMClient

class RAGPipeline:
    def __init__(self, embedder: Embeddings, store: VectorStore, llm: LLMClient):
        self.embedder = embedder
        self.store = store
        self.llm = llm

    def retrieve(self, question: str, k: int = 5) -> List[str]:
        q_emb = self.embedder.embed_query(question)
        hits = self.store.search(q_emb, k)
        return [t for t, _ in hits]
    
    async def generate(self, question: str, context: List[str]) -> str:
        ctx = "\n".join(f"- {c}" for c in context) if context else "(no context)"
        prompt = (
            "You are a helpful RAG assistant. Use the given context to answer.\n\n"
            f"Context:\n{ctx}\n\n"
            f"Question: {question}\n\n"
            "Answer succinctly."
        )
        return await self.llm.complete(prompt)
