
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.services.rag_pipeline import generate_answer
from app.database.connection import get_db
from app.database.models import Document
from app.core.security import get_current_user
import traceback
router = APIRouter(prefix="/chat", tags=["Chat"])


class ChatRequest(BaseModel):
    question: str
    document_id: str
    session_id: str = "default"
    top_k: int = Field(default=3, ge=1, le=10)


@router.post("/ask")
async def ask_question(
    request: ChatRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    document = db.query(Document).filter(
        Document.id == request.document_id,
        Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    try:
        result = generate_answer(
            question=request.question,
            document_id=request.document_id,
            db=db,
            user_id=current_user.id,
            top_k=request.top_k,
            session_id=request.session_id
        )

        return {
            "question": request.question,
            "document_id": request.document_id,
            "session_id": request.session_id,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:
        db.rollback()
        raise HTTPException(
        status_code=500,
        detail=f"CHAT ERROR: {repr(error)}"
    )
