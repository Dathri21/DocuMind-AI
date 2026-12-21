
from pathlib import Path

import chromadb


# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Persistent database directory
CHROMA_DIR = BASE_DIR / "chroma_db"

# Initialize persistent ChromaDB client
client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

# Create or access the document collection
collection = client.get_or_create_collection(
    name="documind_documents",
    metadata={"description": "DocuMind document embeddings"}
)


def store_chunks(
    document_id: str,
    filename: str,
    chunks: list[str],
    embeddings: list[list[float]]
) -> int:
    """
    Store document chunks and their embeddings in ChromaDB.
    """

    if len(chunks) != len(embeddings):
        raise ValueError(
            "Number of chunks and embeddings must match"
        )

    if not chunks:
        return 0

    ids = [
        f"{document_id}_chunk_{index}"
        for index in range(1, len(chunks) + 1)
    ]

    metadatas = [
        {
            "document_id": document_id,
            "filename": filename,
            "chunk_index": index
        }
        for index in range(1, len(chunks) + 1)
    ]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return len(chunks)


def get_collection_count() -> int:
    """
    Return the total number of stored chunks.
    """

    return collection.count()

def delete_document_chunks(document_id: str) -> int:
    results = collection.get(
        where={"document_id": document_id},
        include=[]
    )

    chunk_ids = results["ids"]

    if not chunk_ids:
        return 0

    collection.delete(ids=chunk_ids)

    return len(chunk_ids)
def check_document_chunks(document_id: str):
    results = collection.get(
        where={"document_id": document_id},
        include=["metadatas", "documents"]
    )

    return {
        "total_chunks": len(results["ids"]),
        "ids": results["ids"],
        "metadatas": results["metadatas"]
    }