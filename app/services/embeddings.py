
from sentence_transformers import SentenceTransformer


# Load the embedding model
MODEL_NAME = "all-MiniLM-L6-v2"

model = SentenceTransformer(MODEL_NAME)


def generate_embeddings(texts: list[str]) -> list[list[float]]:
    """
    Convert text chunks into numerical embeddings.
    """

    if not texts:
        return []

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings.tolist()


def get_embedding_dimension() -> int:
    """
    Return the number of dimensions in each embedding.
    """
    return model.get_embedding_dimension()
