
from pathlib import Path

from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Document
from app.core.security import get_current_user
from app.services.comparison import compare_documents


router = APIRouter(
    prefix="/comparison",
    tags=["Document Comparison"]
)

BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"


class ComparisonRequest(BaseModel):
    document_id_1: str
    document_id_2: str


@router.post("/compare")
async def compare_uploaded_documents(
    request: ComparisonRequest,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Find both documents belonging to the logged-in user
    document_1 = db.query(Document).filter(
        Document.id == request.document_id_1,
        Document.user_id == current_user.id
    ).first()

    document_2 = db.query(Document).filter(
        Document.id == request.document_id_2,
        Document.user_id == current_user.id
    ).first()

    if not document_1 or not document_2:
        raise HTTPException(
            status_code=404,
            detail="One or both documents were not found"
        )

    # Locate both uploaded files
    file_path_1 = UPLOAD_DIR / document_1.stored_filename
    file_path_2 = UPLOAD_DIR / document_2.stored_filename

    if not file_path_1.is_file() or not file_path_2.is_file():
        raise HTTPException(
            status_code=404,
            detail="One or both uploaded files are missing"
        )

    try:
        result = compare_documents(
            str(file_path_1),
            str(file_path_2)
        )

        return {
            "message": "Documents compared successfully",
            "document_1": document_1.original_filename,
            "document_2": document_2.original_filename,
            "comparison": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:
        print("COMPARISON ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Document comparison failed"
        )
