"""
retriever.py
Hybrid retrieval: Dense + Sparse, with optional Cross-Encoder reranker.
"""
import os
import pickle
from typing import List, Tuple, Optional, Dict, Any
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# LangChain imports
try:
    from langchain_community.docstore.document import Document
    from langchain_community.vectorstores import Chroma
    from langchain_community.embeddings import HuggingFaceEmbeddings
    from langchain_community.retrievers import BM25Retriever
    LANGCHAIN_AVAILABLE = True
except ImportError:
    LANGCHAIN_AVAILABLE = False

from . import settings

# Optional cross-encoder
try:
    from sentence_transformers import CrossEncoder
    CE_AVAILABLE = True
except Exception:
    CE_AVAILABLE = False
    CrossEncoder = None

def build_vectorstore(docs: List[Document], persist_dir: str) -> Chroma:
    embeddings = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL_NAME)
    db = Chroma.from_documents(docs, embedding=embeddings, persist_directory=persist_dir)
    db.persist()
    return db

def get_dense_retriever(vs: Chroma, k: int = 20):
    return vs.as_retriever(search_type="similarity", search_kwargs={"k": k})

def get_sparse_retriever(docs: List[Document], k: int = 20):
    bm25 = BM25Retriever.from_documents(docs)
    bm25.k = k
    return bm25

def hybrid_search(query: str, dense_ret, sparse_ret, alpha: float = 0.5, top_k: int = 20) -> List[Tuple[Document, float]]:
    """Score-level fusion of dense + sparse."""
    d_docs = dense_ret.get_relevant_documents(query)
    s_docs = sparse_ret.get_relevant_documents(query)

    scores = {}
    # assign pseudo scores if not available
    for rank, d in enumerate(d_docs):
        scores[id(d)] = scores.get(id(d), 0.0) + (1.0 - rank / max(1, len(d_docs))) * alpha
    for rank, s in enumerate(s_docs):
        scores[id(s)] = scores.get(id(s), 0.0) + (1.0 - rank / max(1, len(s_docs))) * (1 - alpha)

    # unify by id order
    id_to_doc = {id(doc): doc for doc in (d_docs + s_docs)}
    fused = sorted([(id_to_doc[i], sc) for i, sc in scores.items()], key=lambda x: x[1], reverse=True)[:top_k]
    return fused

def rerank_cross_encoder(query: str, docs: List[Tuple[Document, float]]) -> List[Tuple[Document, float]]:
    if not CE_AVAILABLE:
        return docs
    model = CrossEncoder(settings.RERANKER_MODEL_NAME)
    pairs = [(query, d.page_content) for d, _ in docs]
    scores = model.predict(pairs)
    reranked = sorted(zip([d for d,_ in docs], scores), key=lambda x: x[1], reverse=True)[: settings.RERANK_TOP_K]
    return [(d, float(s)) for d, s in reranked]
