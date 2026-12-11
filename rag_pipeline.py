
import requests

from embedding_generator import model
from vector_store import collection


def retrieve_relevant_chunks(question, document_ids=None, top_k=5):
    """Retrieve relevant chunks from selected uploaded documents."""

    question_embedding = model.encode(question).tolist()

    query_args = {
        "query_embeddings": [question_embedding],
        "n_results": top_k
    }

    # Filter by selected documents when IDs are provided
    if document_ids:
        query_args["where"] = {
            "document_id": {"$in": [str(doc_id) for doc_id in document_ids]}
        }

    results = collection.query(**query_args)

    retrieved_chunks = []

    if results["documents"] and results["documents"][0]:
        for document, metadata in zip(
            results["documents"][0],
            results["metadatas"][0]
        ):
            retrieved_chunks.append({
                "text": document,
                "page": metadata.get("page", "Unknown"),
                "document_id": metadata.get("document_id", "Unknown"),
                "document_name": metadata.get("document_name", "Unknown")
            })

    return retrieved_chunks


def generate_answer(question, document_ids=None):
    """Generate an answer using multiple uploaded PDFs and Ollama."""

    chunks = retrieve_relevant_chunks(question, document_ids)

    if not chunks:
        return "No relevant information found in the uploaded documents."

    context = "\n\n".join(
        f"[Document ID: {chunk['document_id']} | Page {chunk['page']}]\n{chunk['text']}"
        for chunk in chunks
    )

    prompt = f"""
You are a document question-answering assistant.

Answer the question using ONLY the provided document context.

Instructions:
1. Do not use outside knowledge.
2. Give a clear and accurate answer.
3. If the answer is not available in the context,
   say that the information is not available in the uploaded documents.
4. Do not invent facts or page numbers.

Document Context:
{context}

Question:
{question}

Answer:
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        answer = response.json()["response"].strip()

    except requests.exceptions.RequestException as error:
        return f"Error connecting to Ollama: {error}"

   
    source_pages = sorted(
        set(
            (chunk["document_name"], chunk["page"])
            for chunk in chunks
        ),
        key=lambda item: (
            item[0],
            int(item[1]) if str(item[1]).isdigit() else float("inf")
        )
    )

    sources = ", ".join(
        f"{doc_name} - Page {page}"
        for doc_name, page in source_pages
    )

    if "not available in the uploaded documents" in answer.lower():
        return answer

    return f"{answer}\n\n**Sources:** {sources}"