# backend/app/api/routers/chat.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.api.schemas import ChatIn, ChatOut
from backend.app.db.base import get_db, Base, engine
from backend.app.db.models import ChatSession, Message
from backend.app.api.deps import get_container
from backend.app.container import AppContainer

router = APIRouter(prefix="/chat", tags=["chat"])

@router.on_event("startup")
def _ensure_tables():
    Base.metadata.create_all(bind=engine)

@router.post("", response_model=ChatOut)
async def chat(
    payload: ChatIn,
    db: Session = Depends(get_db),
    container: AppContainer = Depends(get_container),
):
    sess = db.get(ChatSession, payload.session_id)
    if not sess:
        raise HTTPException(status_code=404, detail="session not found")

    # persist user message
    db.add(Message(session_id=payload.session_id, role="user", content=payload.message))
    db.commit()

    # run graph
    state = {"question": payload.message, "context": [], "answer": ""}
    out = await container.graph.ainvoke(state)
    answer = out.get("answer", "") or "(no answer)"

    # persist assistant message
    db.add(Message(session_id=payload.session_id, role="assistant", content=answer))
    db.commit()

    return ChatOut(session_id=payload.session_id, answer=answer, sources=[])
