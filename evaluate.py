
import json
import re
import unicodedata

from pathlib import Path
from rag_pipeline import retrieve_relevant_chunks, generate_answer


# Load evaluation dataset
DATASET_PATH = Path(__file__).parent / "evaluation_dataset.json"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

test_cases = dataset["test_cases"]


def normalize_text(text):
    """Normalize text for comparison."""

    text = unicodedata.normalize("NFKC", str(text))
    return text.casefold().strip()


def calculate_token_f1(expected, actual):
    """Calculate lexical token F1 score."""

    expected_tokens = re.findall(r"\b\w+\b", normalize_text(expected))
    actual_tokens = re.findall(r"\b\w+\b", normalize_text(actual))

    if not expected_tokens or not actual_tokens:
        return 0.0

    expected_counts = {}
    actual_counts = {}

    for token in expected_tokens:
        expected_counts[token] = expected_counts.get(token, 0) + 1

    for token in actual_tokens:
        actual_counts[token] = actual_counts.get(token, 0) + 1

    common = sum(
        min(count, actual_counts.get(token, 0))
        for token, count in expected_counts.items()
    )

    precision = common / len(actual_tokens)
    recall = common / len(expected_tokens)

    if precision + recall == 0:
        return 0.0

    return 2 * precision * recall / (precision + recall)


def evaluate_project():

    total = len(test_cases)

    if total == 0:
        print("No test cases found.")
        return

    retrieval_correct = 0
    document_correct = 0
    page_correct = 0
    answer_scores = []

    print("\n========== RAG PROJECT EVALUATION ==========")

    for index, test in enumerate(test_cases, start=1):

        question = test["question"]
        expected_answer = test["expected_answer"]
        expected_document = normalize_text(test["expected_document"])
        expected_pages = set(test["expected_pages"])

        print(f"\nTest {index}: {question}")

        # Retrieve relevant chunks
        chunks = retrieve_relevant_chunks(question)

        matching_chunks = [
            chunk for chunk in chunks
            if normalize_text(chunk["document_name"]) == expected_document
        ]

        document_found = len(matching_chunks) > 0

        page_found = any(
            int(chunk["page"]) in expected_pages
            for chunk in matching_chunks
        )

        if chunks:
            retrieval_correct += 1

        if document_found:
            document_correct += 1

        if page_found:
            page_correct += 1

        # Generate answer
        actual_answer = generate_answer(question)

        answer_score = calculate_token_f1(
            expected_answer,
            actual_answer
        )

        answer_scores.append(answer_score)

        print("Expected document:", test["expected_document"])
        print("Retrieved document:", document_found)
        print("Expected page found:", page_found)
        print("Generated answer:", actual_answer)

        print(f"Answer token F1: {answer_score * 100:.2f}%")

    # Calculate evaluation metrics
    retrieval_accuracy = retrieval_correct / total * 100
    document_accuracy = document_correct / total * 100
    page_accuracy = page_correct / total * 100
    answer_accuracy = sum(answer_scores) / total * 100

    print("\n========== FINAL RESULTS ==========")

    print(f"Total questions: {total}")
    print(f"Retrieval hit rate: {retrieval_accuracy:.2f}%")
    print(f"Document identification accuracy: {document_accuracy:.2f}%")
    print(f"Page retrieval accuracy: {page_accuracy:.2f}%")
    print(f"Average answer token F1: {answer_accuracy:.2f}%")

    print("\n========== EVALUATION COMPLETED ==========")


if __name__ == "__main__":
    evaluate_project()
