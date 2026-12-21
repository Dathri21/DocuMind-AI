
from app.services.embeddings import (
    generate_embeddings,
    get_embedding_dimension
)

sample_chunks = [
    "Employees are entitled to 12 days of annual leave.",
    "Python is used for backend development.",
    "Employees can request leave through the HR portal."
]

embeddings = generate_embeddings(sample_chunks)

print("Total embeddings:", len(embeddings))
print("Embedding dimension:", get_embedding_dimension())

for index, embedding in enumerate(embeddings, start=1):
    print(f"\nEmbedding {index}")
    print("Vector length:", len(embedding))
    print("First five values:", embedding[:5])
