# Naive RAG System (LangChain + Groq + Chroma)

## Overview
A Retrieval-Augmented Generation (RAG) app that answers questions from your own documents.

## Tech Stack
- LangChain (Python)
- Groq LLM (LLaMA 3)
- HuggingFace embeddings (`all-MiniLM-L6-v2`)
- Chroma vector store
- Streamlit UI

## Setup
```bash
git clone <repo_url>
cd rag-app
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
cp .env.example .env
# Fill GROQ_API_KEY


## New Features (Aug 2025)
- Cross-encoder reranker (HuggingFace `cross-encoder/ms-marco-MiniLM-L-6-v2`).
- Semantic + hierarchical chunking (heading-aware + recursive).
- Garbage-chunk cleanup: header/footer stripping heuristic.
- OCR fallback for noisy PDFs (pdf2image + pytesseract).
- Summarization mode alongside Q&A.
- Strict system prompt, citations in answers, and "I don't know" rule.
- Streamlit file uploads (200MB cap) with per-session vector store.
