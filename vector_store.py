
import chromadb
import hashlib
from pathlib import Path


# Persistent ChromaDB storage
CHROMA_PATH = Path(__file__).parent / "chroma_db"

client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)

# Create or access collection
collection = client.get_or_create_collection(
    name="document_collection"
)



def store_embeddings(embedded_chunks, document_id, document_name):
    """Store embeddings with document names and page metadata."""

    if not embedded_chunks:
        print("No embeddings to store.")
        return 0

    # Remove previous chunks belonging to this document
    existing = collection.get(
        where={"document_id": str(document_id)}
    )

    if existing["ids"]:
        collection.delete(ids=existing["ids"])

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    for index, chunk in enumerate(embedded_chunks):

        unique_string = f"{document_id}_{index}"

        chunk_id = hashlib.sha256(
            unique_string.encode("utf-8")
        ).hexdigest()

        ids.append(chunk_id)
        documents.append(chunk["text"])
        embeddings.append(chunk["embedding"])

        metadatas.append({
            "page": int(chunk["page"]),
            "document_id": str(document_id),
            "document_name": str(document_name)
        })

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("Embeddings stored successfully!")

    return collection.count()

