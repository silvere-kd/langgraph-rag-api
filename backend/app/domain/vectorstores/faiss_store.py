# backend/app/domain/vectorstores/faiss_store.py

import faiss
import numpy as np
from typing import List, Tuple
from backend.app.domain.vectorstores.base import VectorStore

class FAISSVectorStore(VectorStore):
    def __init__(self, dim: int | None = None):
        self.index = None
        self.embs = None
        self.texts: List[str] = []
        self.dim = dim

    def _ensure_index(self, dim: int):
        if self.index is None:
            self.index = faiss.IndexFlatIP(dim)
            self.embs = None
            self.texts = []
            self.dim = dim

    def add(self, embeddings: list[list[float]], texts: list[str]) -> None:
        vecs = np.array(embeddings, dtype=np.float32)
        self._ensure_index(vecs.shape[1])
        if self.embs is None:
            self.embs = vecs
        else:
            self.embs = np.vstack([self.embs, vecs])
        self.index.add(vecs)
        self.texts.extend(texts)

    def search(self, query_emb: list[float], k: int = 5) -> List[Tuple[str, float]]:
        if self.index is None or not self.texts:
            return []
        q = np.array([query_emb], dtype=np.float32)
        scores, idxs = self.index.search(q, min(k, len(self.texts)))
        results: List[Tuple[str, float]] = []
        for i, s in zip(idxs[0], scores[0]):
            if i == -1:
                continue
            results.append((self.texts[i], float(s)))
        return results
