# backend/app/container.py

from backend.app.core.settings import settings
from backend.app.domain.llm.base import LLMClient
from backend.app.domain.llm.ollama import OllamaClient
from backend.app.domain.llm.openai_chat import OpenAIChatClient
from backend.app.domain.embeddings.base import Embeddings
from backend.app.domain.embeddings.sentence_transformers import STEmbeddings
from backend.app.domain.vectorstores.base import VectorStore
from backend.app.domain.vectorstores.faiss_store import FAISSVectorStore
from backend.app.services.rag_pipeline import RAGPipeline
from backend.app.agent.graph import GraphBuilder

class AppContainer:
    """
    Simple, explicit DI container to keep objects organized & testable.
    """
    def __init__(self):
        # Embeddings
        self.embedder: Embeddings = STEmbeddings(settings.embedding_model)

        # Vector store
        # Dim is inferred lazily by FAISSVectorStore when first add() call happens.
        self.store: VectorStore = FAISSVectorStore()

        # LLM client
        self.llm: LLMClient
        if settings.llm_provider.lower() == "ollama":
            self.llm = OllamaClient(model=settings.llm_model, base_url=settings.ollama_base_url)
        elif settings.llm_provider.lower() == "openai":
            if not settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY missing for openai provider")
            self.llm = OpenAIChatClient(model=settings.llm_model, api_key=settings.openai_api_key)
        else:
            raise ValueError(f"Unknown LLM provider: {settings.llm_provider}")

        # Pipeline
        self.pipeline = RAGPipeline(embedder=self.embedder, store=self.store, llm=self.llm)

        # LangGraph
        builder = GraphBuilder(
            retrieve_fn=self.pipeline.retrieve,
            generate_fn=self.pipeline.generate,
        )
        self.graph = builder.build()
