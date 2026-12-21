
from sentence_transformers import CrossEncoder


# Load the reranking model once
MODEL_NAME = "cross-encoder/ms-marco-MiniLM-L-6-v2"

reranker_model = CrossEncoder(MODEL_NAME)


def rerank_chunks(
    question: str,
    retrieved_chunks: list[dict],
    top_k: int = 3
) -> list[dict]:

    if not retrieved_chunks:
        return []

    # Create question and document-text pairs
    pairs = [
        (question, chunk["text"])
        for chunk in retrieved_chunks
    ]

    # Calculate relevance scores
    scores = reranker_model.predict(pairs)

    # Attach scores to retrieved chunks
    reranked_results = []

    for chunk, score in zip(retrieved_chunks, scores):
        result = chunk.copy()
        result["rerank_score"] = float(score)
        reranked_results.append(result)

    # Sort by highest relevance score
    reranked_results.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    return reranked_results[:top_k]
