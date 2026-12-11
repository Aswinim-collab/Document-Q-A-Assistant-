from document_processor import process_pdf

pdf_path = "documents/sample.pdf"

chunks = process_pdf(pdf_path)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks[:3], start=1):
    print(f"\nChunk {i} - Page {chunk['page']}:")
    print(chunk["text"][:300])