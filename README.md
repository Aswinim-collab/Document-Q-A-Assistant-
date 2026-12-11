# 🔎 DocLens AI – Multi-PDF RAG Assistant

An AI-powered Document Question Answering System that allows users to upload multiple PDF documents and ask questions about their contents using Retrieval-Augmented Generation (RAG).

DocLens AI retrieves relevant information from uploaded documents and generates context-aware answers with document and page references using locally running Large Language Models (LLMs).

## 🚀 Features

- **Multiple PDF Upload:** Upload and interact with multiple PDF documents.
- **PDF Text Extraction:** Extract text from uploaded PDF files using PyPDF.
- **Text Chunking:** Split extracted content into smaller chunks for efficient retrieval.
- **Semantic Embeddings:** Convert text chunks into numerical embeddings using Sentence Transformers.
- **Vector Database:** Store and retrieve document embeddings using ChromaDB.
- **Document-Specific Retrieval:** Retrieve relevant information from selected documents or across uploaded documents.
- **AI-Powered Answers:** Generate answers using locally hosted Ollama language models.
- **Source References:** Display document names and page references for retrieved information.
- **Duplicate Detection:** Prevent unnecessary reprocessing of already uploaded files.
- **Interactive Chat Interface:** Ask multiple questions and receive context-aware responses.
- **Local Processing:** Run the language model locally using Ollama.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Streamlit | Interactive web application |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Sentence embedding model |
| ChromaDB | Vector database |
| Ollama | Local LLM execution |
| Qwen2.5:3b | Language model for answer generation |
| Requests | API communication |

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation (RAG) architecture.

### Workflow

1. User uploads one or more PDF documents.
2. The system extracts text from each PDF.
3. Extracted text is divided into smaller chunks.
4. Sentence Transformers generates embeddings for each chunk.
5. Embeddings and metadata are stored in ChromaDB.
6. User submits a question through the Streamlit interface.
7. The question is converted into an embedding.
8. ChromaDB retrieves the most relevant document chunks.
9. Retrieved context is passed to the Ollama language model.
10. The LLM generates an answer based on the retrieved information.
11. The answer is displayed with relevant document and page references.

## 📂 Project Structure

```text
Document_QA_Assistant/
│
├── app.py
├── document_processor.py
├── embedding_generator.py
├── vector_store.py
├── rag_pipeline.py
│
├── documents/
│   └── sample.pdf
│
├── chroma_db/
│
├── test_pdf.py
├── requirements.txt
└── README.md
```

**Main Components**

- `app.py` – Streamlit application and user interface.
- `document_processor.py` – Extracts and chunks PDF text.
- `embedding_generator.py` – Generates semantic embeddings.
- `vector_store.py` – Manages ChromaDB storage and retrieval.
- `rag_pipeline.py` – Retrieves relevant context and generates AI answers.
- `documents/` – Stores sample or uploaded PDF documents.
- `chroma_db/` – Persistent vector database storage.
- `test_pdf.py` – PDF processing test script.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone <your-github-repository-url>
```

```bash
cd Document_QA_Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download and install Ollama:

https://ollama.com/

Pull the required language model:

```bash
ollama pull qwen2.5:3b
```

Start Ollama if it is not already running:

```bash
ollama serve
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 💬 How to Use

1. Open the DocLens AI application.
2. Upload one or more PDF documents.
3. Wait for document processing and embedding generation.
4. Enter your question in the chat interface.
5. The system retrieves relevant information from the uploaded documents.
6. View the AI-generated response along with source document and page references.
7. Continue asking questions about the uploaded documents.

## 🧠 Retrieval-Augmented Generation (RAG)

DocLens AI uses RAG to improve the accuracy and relevance of generated responses.

Instead of relying only on the language model's pre-trained knowledge, the system retrieves relevant information from the uploaded documents and uses that information as context.

**RAG Pipeline:**

```text
PDF Documents
      |
      v
Text Extraction
      |
      v
Text Chunking
      |
      v
Embedding Generation
      |
      v
ChromaDB Vector Storage
      |
      v
User Question
      |
      v
Question Embedding
      |
      v
Similarity Search
      |
      v
Relevant Context
      |
      v
Ollama LLM
      |
      v
AI-Generated Answer
      |
      v
Source References
```

## 🔐 Privacy

- Documents are processed locally.
- Embeddings are stored in a local ChromaDB database.
- The language model runs locally through Ollama.
- No external cloud-based LLM API is required for answer generation.

## 🎯 Project Objective

The main objective of DocLens AI is to simplify information retrieval from multiple PDF documents using Artificial Intelligence and Natural Language Processing.

The system demonstrates how Retrieval-Augmented Generation, semantic search, vector databases, and locally hosted Large Language Models can work together to build an intelligent document question-answering application.

## 👩‍💻 Developed Using

**Python | Streamlit | RAG | NLP | Sentence Transformers | ChromaDB | Ollama | Qwen2.5**

