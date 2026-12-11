import streamlit as st
from rag_pipeline import generate_answer
from document_processor import process_pdf
from embedding_generator import generate_embeddings
from vector_store import store_embeddings
import tempfile
import os

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="DocLens AI",
    page_icon="🔎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #FAF9FF;
    color: #29243A;
}

/* Hide default Streamlit header */
header[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #F0EBF8;
    border-right: 1px solid #E5DCEF;
}

section[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

/* Main container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Headings */
h1, h2, h3 {
    color: #30264A !important;
}

/* Paragraphs */
p {
    color: #625B70;
}

/* Brand */
.brand {
    font-size: 27px;
    font-weight: 800;
    color: #7652B5;
    letter-spacing: -1px;
}

.brand-subtitle {
    color: #81758F;
    font-size: 12px;
    margin-top: -5px;
}

/* Welcome banner */
.hero {
    background: linear-gradient(120deg, #EDE5FA, #F7F2FF);
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #E5D9F5;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 32px;
    margin-bottom: 8px;
}

.hero p {
    font-size: 15px;
    margin-bottom: 0;
}

/* Cards */
.custom-card {
    background: #FFFFFF;
    border: 1px solid #EAE4F1;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 15px;
    box-shadow: 0 3px 12px rgba(70, 45, 100, 0.04);
}

.card-label {
    color: #887D98;
    font-size: 13px;
}

.card-value {
    color: #49356F;
    font-size: 21px;
    font-weight: 700;
    margin-top: 8px;
}

/* Status */
.status {
    display: inline-block;
    background: #E7F5EC;
    color: #348354;
    padding: 5px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
}
/* Buttons */
.stButton > button {
    background: #8059BA !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    padding: 9px 16px;
    font-weight: 700 !important;
}

/* Force button text visibility */
.stButton > button *,
.stButton > button p,
.stButton > button span {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

.stButton > button:hover {
    background: #69439F !important;
    color: #FFFFFF !important;
}

/* Chat input */
.stChatInput textarea {
    background: white !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #ECE6F3;
    border-radius: 14px;
    padding: 12px;
}

/* Divider */
hr {
    border-color: #E7DFEF;
}

/* Footer */
.footer {
    text-align: center;
    color: #A198AD;
    font-size: 12px;
    padding-top: 30px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# SIDEBAR
# ----------------------------------

with st.sidebar:

    st.markdown(
        '<div class="brand">🔎 DocLens AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">Intelligent Document Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    if st.button("＋  New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.markdown("### WORKSPACE")

    st.markdown("📄  Documents")
    st.markdown("💬  Chat Assistant")


    st.markdown("---")

    st.markdown("### 📄 UPLOAD DOCUMENT")

    # MAIN HEADER
# ----------------------------------

st.markdown("""
<div class="hero">
    <h1>Welcome to DocLens AI ✨</h1>
    <p>
        Your intelligent document companion.
        Explore your PDFs, ask questions, and get
        meaningful answers powered by AI.
    </p>
</div>
""", unsafe_allow_html=True)

# ----------------------------------

    
uploaded_file = st.file_uploader(
    "Choose a PDF file",
    type=["pdf"],
    key="pdf_uploader"
)

if uploaded_file is not None:

    file_bytes = uploaded_file.getvalue()

    import hashlib
    file_hash = hashlib.sha256(file_bytes).hexdigest()

    if st.session_state.get("processed_file_hash") != file_hash:

        temp_path = None

        try:
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                temp_file.write(file_bytes)
                temp_path = temp_file.name

            with st.spinner("Processing your PDF..."):

                # Extract text and create chunks
                chunks = process_pdf(temp_path)

                if not chunks:
                    st.error("No readable text found in this PDF.")

                else:
                    # Generate embeddings
                    embedded_chunks = generate_embeddings(chunks)

                    # Store embeddings in ChromaDB
                    store_embeddings(embedded_chunks, file_hash)

                    st.session_state.processed_file_hash = file_hash
                    st.session_state.document_name = uploaded_file.name

                    st.success("PDF processed successfully!")

        except Exception as e:
            st.error(f"PDF processing failed: {e}")

        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

    else:
        st.success("Document is already processed!")

    st.markdown("---")

    st.markdown("### CONNECTED DOCUMENT")

    st.markdown(f"""
    <div class="custom-card">
        <div style="font-size:28px;">📕</div>
        <b style="color:#49356F;">{uploaded_file.name}</b>
        <p style="font-size:12px; margin:5px 0;">
            PDF Document
        </p>
        <span class="status">● Ready to use</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### SYSTEM STATUS")

    st.markdown("""
    <div style="font-size:13px; color:#625B70;">
        🟢 AI Assistant Ready<br><br>
        🟢 Document Connected<br><br>
        🟢 RAG Pipeline
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.caption("Powered by Python • Streamlit • Ollama")

# ----------------------------------
# SESSION STATE
# ----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

# ----------------------------------

# DASHBOARD CARDS
# ----------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="custom-card">
        <div class="card-label">📚 Documents Connected</div>
        <div class="card-value">01</div>
        <div class="card-label">Active PDF document</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="custom-card">
        <div class="card-label">🤖 AI Assistant</div>
        <div class="card-value">Online</div>
        <div class="card-label">Ready to answer questions</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="custom-card">
        <div class="card-label">⚡ Technology</div>
        <div class="card-value">RAG + LLM</div>
        <div class="card-label">Context-based responses</div>
    </div>
    """, unsafe_allow_html=True)

# ----------------------------------
# SUGGESTED QUESTIONS
# ----------------------------------

st.markdown("## Explore Your Document")
st.write("Start by asking something about your uploaded PDF.")

q1, q2 = st.columns(2)

with q1:
    if st.button(
        "📖  Summarize this document",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "Can you summarize this document?"
        )
        st.rerun()

with q2:
    if st.button(
        "🔍  What are the main topics?",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "What are the main topics discussed in this document?"
        )
        st.rerun()

q3, q4 = st.columns(2)

with q3:
    if st.button(
        "💡  Explain the important concepts",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "Explain the important concepts in this document."
        )
        st.rerun()

with q4:
    if st.button(
        "📝  Find key information",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "What is the most important information in this document?"
        )
        st.rerun()

# ----------------------------------
# CHAT SECTION
# ----------------------------------

st.markdown("---")

st.markdown("## 💬 Chat with Your Document")

st.caption(
    "Ask questions and receive AI-powered answers "
    "based on your document."
)

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# Chat input
question = st.chat_input(
    "Ask anything about your document..."
)

# Handle suggested questions
if st.session_state.pending_question:
    question = st.session_state.pending_question
    st.session_state.pending_question = None

# ----------------------------------
# GENERATE ANSWER
# ----------------------------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

   
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("🔎 Analyzing your document..."):

            try:
                document_id = st.session_state.get("processed_file_hash")

                answer = generate_answer(question, document_id)

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")


# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("""
<div class="footer">
    DocLens AI © 2026 | Intelligent Document Understanding
    <br><br>
    Built with Python, Streamlit, RAG and Ollama
</div>
""", unsafe_allow_html=True)
