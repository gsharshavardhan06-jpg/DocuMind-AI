
import streamlit as st

from pdf_loader import extract_pdf_text
from embeddings import create_chunks
from vector_store import create_vector_store
from rag_pipeline import generate_answer


# Page configuration
st.set_page_config(
    page_title="DocuMind AI",
    page_icon="🧠",
    layout="wide"
)


# Custom UI styling
st.markdown("""
<style>
    .stApp {
        background-color: #0f172a;
        color: #f8fafc;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stMetric"] {
        background-color: #1e293b;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #334155;
    }

    .stButton > button {
        background-color: #4f46e5;
        color: white;
        border-radius: 10px;
        border: none;
        width: 100%;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #4338ca;
        color: white;
    }

    h1, h2, h3 {
        color: #f8fafc;
    }

    [data-testid="stChatMessage"] {
        background-color: #1e293b;
        border-radius: 12px;
        padding: 10px;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)


# Session state
defaults = {
    "index": None,
    "chunks": [],
    "messages": [],
    "document_count": 0,
    "page_count": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# Sidebar
with st.sidebar:

    st.title("🧠 DocuMind AI")
    st.caption("Intelligent Document Workspace")

    st.divider()

    uploaded_files = st.file_uploader(
        "Upload PDF documents",
        type=["pdf"],
        accept_multiple_files=True
    )

    st.caption(
        "Document text is sent to Gemini for AI processing. "
        "Avoid uploading confidential documents."
    )

    if st.button("🚀 Process Documents"):

        if not uploaded_files:
            st.warning("Please upload a PDF first.")

        else:
            try:
                with st.spinner("Processing documents..."):

                    documents = []

                    for file in uploaded_files:
                        documents.extend(
                            extract_pdf_text(file)
                        )

                    if not documents:
                        st.error(
                            "No readable text found in the PDFs."
                        )

                    else:
                        chunks = create_chunks(documents)

                        index = create_vector_store(chunks)

                        st.session_state.index = index
                        st.session_state.chunks = chunks

                        st.session_state.document_count = len(
                            {doc["file_name"] for doc in documents}
                        )

                        st.session_state.page_count = len(
                            documents
                        )

                        st.session_state.messages = []

                        st.success("Documents processed successfully!")

            except Exception:
                st.error(
                    "Document processing failed. "
                    "Check the PDF, API configuration and quota."
                )

    st.divider()

    st.subheader("⚙️ AI Engine")

    st.write("**LLM:** Gemini 3.1 Flash-Lite")
    st.write("**Embeddings:** Gemini Embedding")
    st.write("**Vector Store:** FAISS")
    st.write("**Architecture:** RAG")

    st.divider()

    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        st.rerun()

    st.caption("Built using Python and Generative AI")


# Main dashboard
st.title("🧠 DocuMind AI")

st.markdown(
    "### Your Intelligent Document Assistant"
)

st.caption(
    "Transform your PDF documents into interactive knowledge."
)


# Dashboard statistics
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Documents",
        st.session_state.document_count
    )

with col2:
    st.metric(
        "Text Pages",
        st.session_state.page_count
    )

with col3:
    st.metric(
        "Knowledge Chunks",
        len(st.session_state.chunks)
    )

st.divider()


# Chat interface
st.subheader("💬 Chat with your documents")

if st.session_state.index is None:

    st.info(
        "Upload PDF documents using the sidebar "
        "and click Process Documents to begin."
    )

    st.markdown("""
    #### What can DocuMind AI do?

    - 📄 Analyze PDF documents
    - 💬 Answer document-based questions
    - 🔍 Perform semantic search
    - 📝 Summarize retrieved information
    - 📚 Provide source references
    - 🧠 Explain complex concepts
    """)


# Display previous conversations
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            with st.expander("📚 View retrieved sources"):

                for i, source in enumerate(
                    message["sources"], start=1
                ):

                    st.write(
                        f"**Source {i}: "
                        f"{source['file_name']}**"
                    )

                    st.caption(
                        f"Page {source['page']} | "
                        f"Similarity: {source['score']:.3f}"
                    )

                    st.write(source["text"])
                    st.divider()


# User input
question = st.chat_input(
    "Ask anything about your documents...",
    disabled=st.session_state.index is None
)


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        try:
            with st.spinner("Analyzing your documents..."):

                answer, sources = generate_answer(
                    question,
                    st.session_state.index,
                    st.session_state.chunks
                )

                if not answer:
                    answer = "No answer was returned by the AI model."

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })

            st.rerun()

        except Exception:
            st.error(
                "Unable to generate an answer. "
                "Please try again."
            )
