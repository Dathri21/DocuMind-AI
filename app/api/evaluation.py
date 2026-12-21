from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Document
from app.core.security import get_current_user

from app.services.retriever import retrieve_relevant_chunks
from app.services.evaluator import evaluate_retrieval


router = APIRouter(
    prefix="/evaluation",
    tags=["RAG Evaluation"]
)


class EvaluationRequest(BaseModel):
    question: str
    document_id: str
    expected_keywords: list[str] = Field(min_length=1)
    top_k: int = Field(default=3, ge=1, le=10)


@router.post("/retrieval")
async def evaluate_document_retrieval(
    request: EvaluationRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    try:
        document = db.query(Document).filter(
            Document.id == request.document_id,
            Document.user_id == current_user.id
        ).first()

        if not document:
            raise HTTPException(
                status_code=404,
                detail="Document not found"
            )

        retrieved_chunks = retrieve_relevant_chunks(
            question=request.question,
            document_id=request.document_id,
            top_k=request.top_k
        )

        evaluation = evaluate_retrieval(
            retrieved_chunks=retrieved_chunks,
            expected_keywords=request.expected_keywords
        )

        return {
            "message": "Retrieval evaluation completed",
            "question": request.question,
            "document_id": request.document_id,
            "evaluation": evaluation
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error))

    except Exception as error:
        print("EVALUATION ERROR:", repr(error))
        raise HTTPException(
            status_code=500,
            detail="Retrieval evaluation failed"
        )