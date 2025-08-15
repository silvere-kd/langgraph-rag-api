# backend/app/domain/vectorstores/base.py

from abc import ABC, abstractmethod
from typing import List, Tuple

class VectorStore(ABC):
    @abstractmethod
    def add(self, embeddings: list[list[float]], texts: list[str]) -> None:
        raise NotImplementedError
    
    @abstractmethod
    def search(self, query_emb: list[float], k: int = 5) -> List[Tuple[str, float]]:
        raise NotADirectoryError
