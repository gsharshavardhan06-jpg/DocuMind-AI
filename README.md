# 🧠 DocuMind AI — Intelligent Document Assistant

An AI-powered document intelligence application built using Retrieval-Augmented Generation (RAG), Google Gemini, FAISS and Streamlit.

## 📌 Overview

DocuMind AI transforms static PDF documents into interactive knowledge sources. Users can upload documents, ask natural-language questions and receive contextual AI-generated answers with source references.

## 🚀 Features

- Multiple PDF document uploads
- Automatic PDF text extraction
- Intelligent text chunking
- AI-powered semantic search
- FAISS vector database
- Retrieval-Augmented Generation (RAG)
- Document-based question answering
- Summarization of retrieved content
- MCQ generation
- Page-level source references
- Document relevance-based responses
- Session-based conversation history
- Interactive Streamlit dashboard

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming |
| Streamlit | User interface |
| Google Gemini 3.1 Flash-Lite | Answer generation |
| Gemini Embedding 001 | Text embeddings |
| FAISS | Vector similarity search |
| PyMuPDF | PDF text extraction |
| NumPy | Numerical operations |
| Python-dotenv | Environment configuration |

## 🏗️ System Architecture

```text
PDF Upload
    ↓
Text Extraction (PyMuPDF)
    ↓
Text Chunking
    ↓
Gemini Embeddings (3072 dimensions)
    ↓
FAISS Vector Database
    ↓
User Question
    ↓
Semantic Similarity Search
    ↓
Context Retrieval
    ↓
Gemini LLM
    ↓
AI Answer with Source Citations
```

## 📂 Project Structure

```text
DocuMind-AI/
├── app.py
├── pdf_loader.py
├── embeddings.py
├── vector_store.py
├── rag_pipeline.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Local Installation

Clone the repository and open it in VS Code.

Create a virtual environment:

```powershell
py -3.12 -m venv .venv
```

Install the required dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Run the application:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## 🧪 Testing

The following components were tested during development:

- Gemini API connectivity
- 3072-dimensional embedding generation
- FAISS semantic similarity search
- RAG-based answer generation
- PDF-based question answering
- Source citation generation
- Refusal of an unrelated question

## ⚠️ Current Limitations

- Requires internet connectivity and a valid Gemini API key.
- API quotas and service availability may affect performance.
- Image-only scanned PDFs require additional OCR support.
- Summarization currently uses retrieved chunks rather than the entire document.
- AI