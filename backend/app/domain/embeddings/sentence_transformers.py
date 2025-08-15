# backend/app/domain/embeddings/sentence_transformers.py

from sentence_transformers import SentenceTransformer
from backend.app.domain.embeddings.base import Embeddings
from typing import List

class STEmbeddings(Embeddings):
    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: List[str]) -> list[list[float]]:
        return self.model.encode(texts, normalize_embeddings=True).tolist()

    def embed_query(self, text: str) -> list[float]:
        return self.model.encode([text], normalize_embeddings=True)[0].tolist()
