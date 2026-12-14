
import faiss
import numpy as np


def create_vector_index(embeddings):

    # Convert embeddings into float32 format
    vectors = np.array(embeddings).astype("float32")

    # Get vector dimensions
    dimension = vectors.shape[1]

    # Create FAISS index
    index = faiss.IndexFlatL2(dimension)

    # Add embeddings to the index
    index.add(vectors)

    return index


def search_similar_vectors(index, query_embedding, top_k=3):

    # Convert query into the required format
    query_vector = np.array(
        [query_embedding]
    ).astype("float32")

    # Search for similar vectors
    distances, indices = index.search(query_vector, top_k)

    return distances, indices
