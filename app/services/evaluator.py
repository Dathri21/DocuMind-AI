
def evaluate_retrieval(
    retrieved_chunks: list[dict],
    expected_keywords: list[str]
) -> dict:

    if not retrieved_chunks:
        return {
            "total_chunks": 0,
            "relevant_chunks": 0,
            "precision": 0.0,
            "matched_keywords": []
        }

    relevant_chunks = 0
    matched_keywords = set()

    for chunk in retrieved_chunks:
        chunk_text = chunk["text"].lower()

        chunk_matches = [
            keyword
            for keyword in expected_keywords
            if keyword.lower() in chunk_text
        ]

        if chunk_matches:
            relevant_chunks += 1
            matched_keywords.update(chunk_matches)

    precision = relevant_chunks / len(retrieved_chunks)

    return {
        "total_chunks": len(retrieved_chunks),
        "relevant_chunks": relevant_chunks,
        "precision": round(precision, 4),
        "matched_keywords": sorted(matched_keywords)
    }
