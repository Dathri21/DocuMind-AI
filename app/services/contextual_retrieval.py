
def add_context_to_chunks(
    chunks: list[str],
    document_name: str
) -> list[str]:

    contextualized_chunks = []

    for index, chunk in enumerate(chunks, start=1):

        context = (
            f"Document: {document_name}\n"
            f"Chunk number: {index}\n"
        )

        contextualized_chunk = (
            context + "\n" + chunk
        )

        contextualized_chunks.append(contextualized_chunk)

    return contextualized_chunks
