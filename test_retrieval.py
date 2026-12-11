
import hashlib
from pathlib import Path

from rag_pipeline import generate_answer

# Find the PDF used for testing
pdf_path = Path("documents/sample.pdf")
# Calculate the same document ID used by app.py
file_bytes = pdf_path.read_bytes()
document_id = hashlib.sha256(file_bytes).hexdigest()

# Ask a question whose answer should not be in your DBMS notes
question = "Who is the Prime Minister of Japan?"

answer = generate_answer(question, document_id)

print("\nQuestion:", question)
print("\nGenerated Answer:")
print(answer)
