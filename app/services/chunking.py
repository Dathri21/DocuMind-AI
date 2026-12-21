
import re


def split_into_chunks(
    text: str,
    chunk_size: int = 1000,
    chunk_overlap: int = 200
) -> list[str]:
    """
    Split cleaned document text into chunks
    while trying to preserve paragraph and sentence boundaries.
    """

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be non-negative and smaller than chunk size"
        )

    # Split text into paragraphs
    paragraphs = re.split(r"\n\s*\n", text.strip())

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        paragraph = paragraph.strip()

        if not paragraph:
            continue

        # Split very large paragraphs into sentences
        if len(paragraph) > chunk_size:
            sentences = re.split(r"(?<=[.!?])\s+", paragraph)
        else:
            sentences = [paragraph]

        for sentence in sentences:
            sentence = sentence.strip()

            if not sentence:
                continue

            if len(sentence) > chunk_size:
                # Split an unusually long sentence into smaller pieces
                pieces = [
                    sentence[i:i + chunk_size]
                    for i in range(0, len(sentence), chunk_size)
                ]
            else:
                pieces = [sentence]

            for piece in pieces:
                if not current_chunk:
                    current_chunk = piece

                elif len(current_chunk) + len(piece) + 1 <= chunk_size:
                    current_chunk += " " + piece

                else:
                    chunks.append(current_chunk)

                    overlap_text = current_chunk[-chunk_overlap:] if chunk_overlap else ""
                    current_chunk = (overlap_text + " " + piece).strip()

                    # Ensure the new chunk never exceeds the limit
                    if len(current_chunk) > chunk_size:
                        current_chunk = current_chunk[-chunk_size:]

    if current_chunk:
        chunks.append(current_chunk)

    return chunks
