# backend/app/main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.core.settings import settings
from backend.app.core.logging import setup_logging, logger
from backend.app.container import AppContainer

from backend.app.api.routers.health import router as health_router
from backend.app.api.routers.sessions import router as sessions_router
from backend.app.api.routers.documents import router as documents_router
from backend.app.api.routers.chat import router as chat_router

def create_app() -> FastAPI:
    setup_logging()
    app = FastAPI(
        title="RAG Agent API",
        version="0.1.0",
        description="Clean OOP LangGraph RAG with FastAPI",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_allow_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Wire container
    app.state.container = AppContainer()  # type: ignore[attr-defined]
    logger.info("container_initialized")

    # Routers
    app.include_router(health_router)
    app.include_router(sessions_router)
    app.include_router(documents_router)
    app.include_router(chat_router)

    @app.get("/")
    async def root():
        return {"message": "RAG Agent API is running!"}

    return app

app = create_app()
