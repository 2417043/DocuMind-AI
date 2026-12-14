from services.embedding_service import generate_embeddings
from services.vector_store import (
    create_vector_index,
    search_similar_vectors
)

texts = [
    "Machine learning helps computers learn from data.",
    "Artificial intelligence is transforming technology.",
    "I like eating pizza."
]

# Generate embeddings
embeddings = generate_embeddings(texts)

# Create FAISS index
index = create_vector_index(embeddings)

# Create a query embedding
query = "How do computers learn?"

query_embedding = generate_embeddings([query])[0]

# Search for similar vectors
distances, indices = search_similar_vectors(
    index,
    query_embedding,
    top_k=2
)

print("Search results:")

for i, idx in enumerate(indices[0]):
    print("Text:", texts[idx])
    print("Distance:", distances[0][i])