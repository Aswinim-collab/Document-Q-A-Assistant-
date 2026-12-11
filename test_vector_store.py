
import hashlib

from document_processor import process_pdf
from embedding_generator import generate_embeddings
from vector_store import store_embeddings, collection

pdf_path = "documents/sample.pdf"

# Generate the same document ID used by app.py
with open(pdf_path, "rb") as file:
    file_hash = hashlib.sha256(file.read()).hexdigest()

# Extract and split PDF
chunks = process_pdf(pdf_path)

# Generate embeddings
embedded_chunks = generate_embeddings(chunks)

# Store using the SHA256 document ID
total = store_embeddings(embedded_chunks, file_hash)

print("Document ID:", file_hash)
print("Total records in ChromaDB:", total)

# Verify records for this document
results = collection.get(
    where={"document_id": file_hash},
    limit=2
)

print("\nStored document samples:")
for document, metadata in zip(
    results["documents"],
    results["metadatas"]
):
    print("Page:", metadata["page"])
    print("Text:", document[:100])
    print("-------------------")
