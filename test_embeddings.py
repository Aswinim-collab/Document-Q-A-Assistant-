
from document_processor import process_pdf
from embedding_generator import generate_embeddings

# Change this to your actual PDF file name
pdf_path = "documents/sample.pdf"

# Extract and split PDF text
chunks = process_pdf(pdf_path)

# Generate embeddings
results = generate_embeddings(chunks)

# Display results
print("Total chunks:", len(results))
print("Embedding size:", len(results[0]["embedding"]))
print("\nFirst chunk:")
print(results[0]["text"][:200])
