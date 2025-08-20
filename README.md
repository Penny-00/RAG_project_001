# DocuSense-- turning long reads into quick insights.

## 🚀 Project Overview
This project is a Retrieval-Augmented Generation (RAG) application designed for interactive Q&A and summarization over user-provided PDF documents. Unlike static RAG setups, this app emphasizes flexibility, transparency, and retrieval quality by combining dense, sparse, and hybrid retrievers, reranking, and semantic + hierarchical chunking.

## Key features
- Groq API integration (instead of OpenAI) for fast inference
- Hybrid retrieval system
    - Switch between dense, sparse, and hybrid retrieval

    - Adjust k values and weights live in the UI

    - Compare retrieval strategies without touching code

    - View retrieved chunks alongside answers (critical for tuning)

- Embedding model: sentence-transformers/all-MiniLM-L6-v2

- Vector store: ChromaDB 

- Cross-encoder reranker to improve retrieval quality

- Semantic + hierarchical chunking pipeline

- Handles garbage chunks (e.g., removes headers/footers)

- Full OCR support and is ready to handle any type of PDF, including scanned documents and those with embedded images!

- Summarization mode in addition to Q&A

- Hallucination prevention

    - Strict system prompt with “I don’t know” fallback

    - Source citations displayed with answers

-  Flexible session context

    - Users upload their own PDFs directly in the Streamlit UI

    - Each session has its own isolated document context

## 🛠️ Tech Stack
- Framework : LangChain (Python)
- Language Models: Groq API

- Embeddings: sentence-transformers/all-MiniLM-L6-v2

- Vector Store: ChromaDB

- Sparse Retrieval: BM25 / Elasticsearch (depending on config)

- Reranker: Cross-encoder (e.g., cross-encoder/ms-marco-MiniLM-L-6-v2)

- Chunking: Semantic + hierarchical chunking pipeline with OCR fallback

- Frontend: Streamlit

## ⚙️ Setup Instructions
### 1. Clone the repository
```bash
git clone <https://github.com/Penny-00/RAG_project_001>
cd rag-app
```
### 2. Create and activate virtual environment
```bash
python -m venv .venv
source .venv/bin/activate  # or 
.venv\Scripts\activate # on Windows
```
### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 4. Set environment variables
Create a .env file in the root directory with:
```
cp .env.example .env
GROQ_API_KEY=your_api_key_here
```
### 5. Run the app
```bash
streamlit run app/main.py
```
## 📂 Usage
1. Open the app in your browser.

2. Upload one or more PDF files.

3. Choose retrieval strategy (dense / sparse / hybrid).

4. Adjust k values and hybrid weights live in the UI.

5. Ask questions or switch to summarization mode.

6. View retrieved chunks + citations under each answer.

## 💡 Example Queries
- Q: “Summarize Chapter 2 of the uploaded textbook.”

- Q: “What are the main limitations of method X described in this paper?”

- Q: “Who are the authors and what affiliations do they list?”

_Answer is shown along with retrieved chunks for transparency._
## ⚠️ Limitations / Known Issues
- OCR fallback (Tesseract) must be installed on the host machine *(in a safe path)* for scanned PDFs. If unavailable, image-based PDFs may not process correctly.
    - i.e  (e.g., C:\Tesseract-OCR\ or Linux /usr/bin/ via apt), so admin access isn't required.
If installed under C:\Program Files\... with default options, user will encounter error.

- Large PDFs (>200MB) may slow down chunking and indexing.

- Retrieval performance depends on quality of embeddings; reranker improves results but adds latency.
## ✅ Roadmap
-  Add caching for embeddings to speed up re-uploads

 - Expand support for multi-format documents (Word, HTML, etc.)

 - Integrate evaluation metrics for retrieval quality tuning
 - Ship a Docker image that has both app and Tesseract pre-installed. For ease of use.