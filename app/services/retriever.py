
from app.services.embeddings import generate_embeddings
from app.services.vector_store import collection


def retrieve_relevant_chunks(
    question: str,
    document_id: str | None = None,
    top_k: int = 3
) -> list[dict]:

    if not question.strip():
        raise ValueError("Question cannot be empty")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero")

    # Check whether the vector database contains data
    total_chunks = collection.count()

    if total_chunks == 0:
        return []

    # Generate question embedding
    question_embedding = generate_embeddings([question])[0]

    # Apply document-level metadata filter
    query_filter = None

    if document_id:
        query_filter = {"document_id": document_id}

    # Search ChromaDB
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=min(top_k, total_chunks),
        where=query_filter,
        include=["documents", "metadatas", "distances"]
    )

    retrieved_chunks = []

    if not results["documents"] or not results["documents"][0]:
        return []

    for index, document in enumerate(results["documents"][0]):

        retrieved_chunks.append({
            "text": document,
            "metadata": results["metadatas"][0][index],
            "distance": results["distances"][0][index]
        })

    return retrieved_chunks
