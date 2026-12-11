
from sentence_transformers import SentenceTransformer


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    """Convert text chunks into numerical embeddings."""

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(texts)

    results = []

    for chunk, embedding in zip(chunks, embeddings):
        results.append({
            "text": chunk["text"],
            "page": chunk["page"],
            "embedding": embedding.tolist()
        })

    return results
