
from app.services.chunking import split_into_chunks

sample_text = """
Python is a popular programming language.
It is used in backend development.

FastAPI is a Python framework.
It helps developers build REST APIs.

ChromaDB is a vector database.
It stores embeddings for similarity search.
"""

chunks = split_into_chunks(
    sample_text,
    chunk_size=100,
    chunk_overlap=20
)

for index, chunk in enumerate(chunks, start=1):
    print(f"\nCHUNK {index}")
    print(chunk)
    print("Length:", len(chunk))

print("\nTotal chunks:", len(chunks))
