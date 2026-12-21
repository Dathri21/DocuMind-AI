
from pathlib import Path

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Document
from app.core.security import get_current_user
from app.services.information_extractor import extract_information


router = APIRouter(
    prefix="/extraction",
    tags=["Information Extraction"]
)

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"


class ExtractionRequest(BaseModel):
    document_id: str
    query: str


@router.post("/extract")
async def extract_document_information(
    request: ExtractionRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Verify document ownership
    document = db.query(Document).filter(
        Document.id == request.document_id,
        Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    file_path = UPLOAD_DIR / document.stored_filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded document file not found"
        )

    try:
        result = extract_information(
            str(file_path),
            request.query
        )

        return {
            "message": "Information extracted successfully",
            "document_id": request.document_id,
            "filename": document.original_filename,
            "query": request.query,
            "extracted_information": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:
        print("EXTRACTION ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Information extraction failed"
        )
