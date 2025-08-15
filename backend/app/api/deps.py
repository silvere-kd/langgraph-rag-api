# backend/app/api/deps.py

from fastapi import Request
from backend.app.container import AppContainer

def get_container(request: Request) -> AppContainer:
    return request.app.state.container  # type: ignore[attr-defined]
