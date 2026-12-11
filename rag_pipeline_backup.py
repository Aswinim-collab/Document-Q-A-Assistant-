
import requests

from embedding_generator import model
from vector_store import collection


def retrieve_relevant_chunks(question, document_id, top_k=3):
    """Retrieve relevant chunks from a specific uploaded document."""

    question_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
        where={"document_id": str(document_id)}
    )

    retrieved_chunks = []

    if results["documents"] and results["documents"][0]:
        for document, metadata in zip(
            results["documents"][0],
            results["metadatas"][0]
        ):
            retrieved_chunks.append({
                "text": document,
                "page": metadata.get("page", "Unknown")
            })

    return retrieved_chunks


def generate_answer(question, document_id):
    """Generate an answer using retrieved PDF content and Ollama."""

    # Retrieve relevant chunks
    chunks = retrieve_relevant_chunks(question, document_id)

    if not chunks:
        return "No relevant information found in the document."

    # Include page numbers in the context
    context = "\n\n".join(
        f"[Page {chunk['page']}]\n{chunk['text']}"
        for chunk in chunks
    )

    # Create the prompt
    prompt = f"""
You are a document question-answering assistant.

Answer the question using ONLY the provided document context.

Instructions:
1. Do not use outside knowledge.
2. Give a clear and accurate answer.
3. If the answer is not available in the context,
   say that the information is not available in the document.
4. Do not invent facts or page numbers.

Document Context:
{context}

Question:
{question}

Answer:
"""

    # Send request to Ollama
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen2.5:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        answer = response.json()["response"].strip()

    except requests.exceptions.RequestException as error:
        return f"Error connecting to Ollama: {error}"

    # Collect source page numbers
    source_pages = sorted(
        set(chunk["page"] for chunk in chunks),
        key=lambda page: int(page) if str(page).isdigit() else float("inf")
    )

    sources = ", ".join(
        f"Page {page}" for page in source_pages
    )

    return f"{answer}\n\n**Source:** {sources}"
