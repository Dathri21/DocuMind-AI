
from pathlib import Path

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Document
from app.core.security import get_current_user
from app.services.summarizer import summarize_document


router = APIRouter(
    prefix="/summaries",
    tags=["Summaries"]
)

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"


@router.post("/{document_id}")
async def summarize_uploaded_document(
    document_id: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Verify that the document belongs to the logged-in user
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    # Locate the stored document
    file_path = UPLOAD_DIR / document.stored_filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded document file not found"
        )

    try:
        summary = summarize_document(str(file_path))

        return {
            "message": "Document summarized successfully",
            "document_id": document_id,
            "filename": document.original_filename,
            "summary": summary
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:
        print("SUMMARIZATION ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Document summarization failed"
        )
