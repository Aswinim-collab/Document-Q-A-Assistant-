
import hashlib

from rag_pipeline import generate_answer

pdf_path = "documents/sample.pdf"

# Generate the same document ID
with open(pdf_path, "rb") as file:
    document_id = hashlib.sha256(file.read()).hexdigest()

questions = [
    "What is a DBMS?",
    "What is an RDBMS?",
    "What are database constraints?",
    "Explain ACID properties.",
    "What are primary keys and foreign keys?",
    "Who invented the computer?"
]

for question in questions:
    print("\n" + "=" * 60)
    print("Question:", question)
    print("=" * 60)

    answer = generate_answer(question, document_id)

    print("AI Answer:", answer)
