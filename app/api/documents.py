
from pathlib import Path
from uuid import uuid4

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Depends
)
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import Document
from app.core.security import get_current_user

from app.services.document_processor import extract_document_text
from app.services.text_cleaner import clean_text
from app.services.chunking import split_into_chunks
from app.services.embeddings import generate_embeddings
from app.services.vector_store import store_chunks
from app.services.retriever import retrieve_relevant_chunks
from app.services.contextual_retrieval import add_context_to_chunks
from app.services.vector_store import store_chunks, delete_document_chunks

router = APIRouter(prefix="/documents", tags=["Documents"])


BASE_DIR = Path(__file__).resolve().parents[2]
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}
MAX_FILE_SIZE = 10 * 1024 * 1024


def get_owned_document(
    document_id: str,
    current_user,
    db: Session
) -> Document:
    document = db.query(Document).filter(
        Document.id == document_id,
        Document.user_id == current_user.id
    ).first()

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document


# --------------------------------------------------
# 1. Upload Document
# --------------------------------------------------

@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are supported"
        )

    content = await file.read(MAX_FILE_SIZE + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds the 10 MB limit"
        )

    document_id = uuid4().hex
    unique_filename = f"{document_id}{extension}"
    file_path = UPLOAD_DIR / unique_filename

    try:
        file_path.write_bytes(content)

        document = Document(
            id=document_id,
            original_filename=file.filename,
            stored_filename=unique_filename,
            file_type=extension,
            file_size=len(content),
            user_id=current_user.id
        )

        db.add(document)
        db.commit()

        return {
            "message": "Document uploaded successfully",
            "document_id": document_id,
            "original_filename": file.filename,
            "stored_filename": unique_filename,
            "file_size": len(content),
            "file_type": extension
        }

    except Exception:
        db.rollback()

        if file_path.exists():
            file_path.unlink()

        raise HTTPException(
            status_code=500,
            detail="Document upload failed"
        )


# --------------------------------------------------
# 2. Process Document
# --------------------------------------------------

@router.post("/{document_id}/process")
async def process_document(
    document_id: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    document_record = get_owned_document(
        document_id,
        current_user,
        db
    )

    file_path = UPLOAD_DIR / document_record.stored_filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded document file not found"
        )

    try:
        extracted_text = extract_document_text(file_path)

        cleaned_text = clean_text(extracted_text)

        chunks = split_into_chunks(
            cleaned_text,
            chunk_size=1000,
            chunk_overlap=200
        )

        return {
            "message": "Document processed successfully",
            "document_id": document_id,
            "filename": file_path.name,
            "original_character_count": len(extracted_text),
            "cleaned_character_count": len(cleaned_text),
            "total_chunks": len(chunks),
            "chunks": [
                {
                    "chunk_id": index,
                    "text": chunk,
                    "character_count": len(chunk)
                }
                for index, chunk in enumerate(chunks, start=1)
            ]
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Document processing failed"
        )


# --------------------------------------------------
# 3. Index Document
# --------------------------------------------------

@router.post("/{document_id}/index")
async def index_document(
    document_id: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    document_record = get_owned_document(
        document_id,
        current_user,
        db
    )

    file_path = UPLOAD_DIR / document_record.stored_filename

    if not file_path.is_file():
        raise HTTPException(
            status_code=404,
            detail="Uploaded document file not found"
        )

    try:
        extracted_text = extract_document_text(file_path)

        cleaned_text = clean_text(extracted_text)

        chunks = split_into_chunks(
            cleaned_text,
            chunk_size=1000,
            chunk_overlap=200
        )

        if not chunks:
            raise ValueError("No text chunks generated from document")

        contextualized_chunks = add_context_to_chunks(
            chunks=chunks,
            document_name=document_record.original_filename
        )

        embeddings = generate_embeddings(contextualized_chunks)

        stored_count = store_chunks(
            document_id=document_id,
            filename=document_record.original_filename,
            chunks=contextualized_chunks,
            embeddings=embeddings
        )

        return {
            "message": "Document indexed successfully",
            "document_id": document_id,
            "filename": document_record.original_filename,
            "total_chunks": len(chunks),
            "contextualized_chunks": len(contextualized_chunks),
            "generated_embeddings": len(embeddings),
            "stored_chunks": stored_count
        }

    except ValueError as error:
        raise HTTPException(
            status_code=422,
            detail=str(error)
        )

    except Exception as error:
        print("DOCUMENT INDEXING ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Document indexing failed"
        )

# --------------------------------------------------
# 4. List Documents Belonging to Logged-in User
# --------------------------------------------------

@router.get("/")
def list_documents(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    documents = db.query(Document).filter(
        Document.user_id == current_user.id
    ).order_by(Document.created_at.desc()).all()

    return {
        "total_documents": len(documents),
        "documents": [
            {
                "document_id": document.id,
                "original_filename": document.original_filename,
                "stored_filename": document.stored_filename,
                "file_type": document.file_type,
                "file_size": document.file_size,
                "created_at": document.created_at
            }
            for document in documents
        ]
    }

# --------------------------------------------------
# 5. Delete Document
# --------------------------------------------------

@router.delete("/{document_id}")
def delete_document(
    document_id: str,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    document = get_owned_document(
        document_id,
        current_user,
        db
    )

    file_path = UPLOAD_DIR / document.stored_filename

    try:
        # Delete document chunks from ChromaDB
        deleted_chunks = delete_document_chunks(document_id)

        # Delete physical file
        if file_path.exists():
            file_path.unlink()

        # Delete metadata from PostgreSQL
        db.delete(document)
        db.commit()

        return {
            "message": "Document deleted successfully",
            "document_id": document_id,
            "deleted_chunks": deleted_chunks
        }

    except Exception as error:
        db.rollback()
        print("DOCUMENT DELETION ERROR:", repr(error))

        raise HTTPException(
            status_code=500,
            detail="Document deletion failed"
        )
