from services.embedding_service import generate_embeddings

texts = [
    "Machine learning helps computers learn from data.",
    "Artificial intelligence is transforming technology.",
    "I like eating pizza."
]

embeddings = generate_embeddings(texts)

print("Embedding shape:", embeddings.shape)

print("\nFirst embedding:")
print(embeddings[0])

print("\nTotal embeddings:", len(embeddings))