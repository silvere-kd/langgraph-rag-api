# backend/app/api/routers/sessions.py

import uuid
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.db.base import get_db, Base, engine
from backend.app.db.models import ChatSession
from backend.app.api.schemas import CreateSessionOut

router = APIRouter(prefix="/sessions", tags=["sessions"])

@router.on_event("startup")
def _ensure_tables():
    Base.metadata.create_all(bind=engine)

@router.post("", response_model=CreateSessionOut)
def create_session(db: Session = Depends(get_db)):
    sid = str(uuid.uuid4())
    sess = ChatSession(id=sid)
    db.add(sess)
    db.commit()
    return CreateSessionOut(session_id=sid)
