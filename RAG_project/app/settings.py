import os
from dotenv import load_dotenv
import sys
import pathlib

# Add the parent directory to Python path to import config
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import config

# Load environment variables
load_dotenv()

# === API Keys ===
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# === Paths ===
VECTOR_STORE_DIR = os.getenv("VECTOR_STORE_DIR", config.VECTOR_STORE_DIR)
SESSION_VECTOR_DIR = os.getenv("SESSION_VECTOR_DIR", config.SESSION_VECTOR_DIR)

# === Embeddings & Models ===
EMBEDDING_MODEL_NAME = os.getenv("EMBEDDING_MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")

# Cross-encoder reranker model (HuggingFace)
RERANKER_MODEL_NAME = os.getenv("RERANKER_MODEL_NAME", "cross-encoder/ms-marco-MiniLM-L-6-v2")
RERANK_TOP_K = int(os.getenv("RERANK_TOP_K", "20"))

# === Chunking ===
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "800"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "120"))
USE_SEMANTIC_CHUNKING = os.getenv("USE_SEMANTIC_CHUNKING", "true").lower() == "true"
USE_HIERARCHICAL_CHUNKING = os.getenv("USE_HIERARCHICAL_CHUNKING", "true").lower() == "true"

# === OCR / Parsing ===
ENABLE_OCR_FALLBACK = os.getenv("ENABLE_OCR_FALLBACK", "true").lower() == "true"
OCR_LANG = os.getenv("OCR_LANG", "eng")
PDF_TEXT_MIN_CHARS_PER_PAGE = int(os.getenv("PDF_TEXT_MIN_CHARS_PER_PAGE", "50"))  # if less, treat as 'noisy'

# === Streamlit / Uploads ===
MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "200"))  # session upload cap

# === LLM Settings (Groq) ===
# Popular Groq models: llama-3.1-8b-instant, llama-3.1-70b-versatile, mixtral-8x7b-32768
LLM_MODEL_NAME = os.getenv("LLM_MODEL_NAME", "llama-3.1-8b-instant")
LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.1"))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "1024"))
