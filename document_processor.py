
from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    """Extract text from every page of a PDF."""

    reader = PdfReader(pdf_path)
    pages = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""

        if text.strip():
            pages.append({
                "text": text,
                "page": page_number
            })

    return pages


def split_text_into_chunks(text, chunk_size=800, overlap=150):
    """Split long text into smaller overlapping chunks."""

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def process_pdf(pdf_path):
    """Extract PDF text and split it into chunks."""

    pages = extract_text_from_pdf(pdf_path)
    all_chunks = []

    for page in pages:
        chunks = split_text_into_chunks(page["text"])

        for chunk in chunks:
            all_chunks.append({
                "text": chunk,
                "page": page["page"]
            })

    return all_chunks
