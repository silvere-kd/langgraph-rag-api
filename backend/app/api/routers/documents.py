# backend/app/api/routers/documents.py

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.app.db.base import get_db, Base, engine
from backend.app.db.models import Document
from backend.app.api.schemas import DocumentIn, DocumentOut
from backend.app.api.deps import get_container
from backend.app.container import AppContainer

router = APIRouter(prefix="/documents", tags=["documents"])

@router.on_event("startup")
def _ensure_tables():
    Base.metadata.create_all(bind=engine)

@router.post("", response_model=DocumentOut)
def upsert_document(
    payload: DocumentIn,
    db: Session = Depends(get_db),
    container: AppContainer = Depends(get_container),
):
    # persist
    doc = Document(title=payload.title, content=payload.content)
    db.add(doc)
    db.commit()
    db.refresh(doc)

    # embed + add to vector store
    emb = container.embedder.embed_documents([payload.content])
    container.store.add(emb, [payload.content])

    return DocumentOut(id=doc.id, title=doc.title)
