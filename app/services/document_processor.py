
from pathlib import Path

import pymupdf
from docx import Document


def extract_pdf_text(file_path: Path) -> str:
    """Extract text from a PDF document."""

    extracted_pages = []

    with pymupdf.open(file_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            page_text = page.get_text()

            if page_text.strip():
                extracted_pages.append(
                    f"[Page {page_number}]\n{page_text}"
                )

    return "\n\n".join(extracted_pages)


def extract_docx_text(file_path: Path) -> str:
    """Extract text from a DOCX document."""

    document = Document(file_path)

    paragraphs = [
        paragraph.text
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n\n".join(paragraphs)


def extract_txt_text(file_path: Path) -> str:
    """Extract text from a TXT document."""

    return file_path.read_text(
        encoding="utf-8",
        errors="replace"
    )


def extract_document_text(file_path: Path) -> str:
    """Select the correct extraction method."""

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        text = extract_pdf_text(file_path)

    elif extension == ".docx":
        text = extract_docx_text(file_path)

    elif extension == ".txt":
        text = extract_txt_text(file_path)

    else:
        raise ValueError("Unsupported document format")

    if not text.strip():
        raise ValueError(
            "No readable text found in the document"
        )

    return text

