import os
import tempfile
import shutil
import streamlit as st
from typing import List, Tuple
from . import settings
from .ingest import ingest_paths
from .retriever import build_vectorstore, get_dense_retriever, get_sparse_retriever, hybrid_search, rerank_cross_encoder
from .chain import make_qa_chain, make_summarize_chain

st.set_page_config(page_title="RAG+ (Hybrid + Reranker + OCR + Summarize)", layout="wide")
st.title("📚 RAG+ — Hybrid Retrieval with Cross-Encoder Reranking")

# Session state
if "session_dir" not in st.session_state:
    st.session_state.session_dir = os.path.join(settings.SESSION_VECTOR_DIR, st.session_state.get("run_id", "sess"))
    os.makedirs(st.session_state.session_dir, exist_ok=True)
if "docs" not in st.session_state:
    st.session_state.docs = []
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

# --- Sidebar controls ---
with st.sidebar:
    st.header("Settings")
    mode = st.radio("Mode", ["Q&A", "Summarize"], index=0)
    st.subheader("Hybrid weights")
    alpha = st.slider("Dense vs Sparse weight (alpha)", 0.0, 1.0, 0.6, 0.05)
    top_k = st.slider("Top K Retrieved", 5, 50, 20, 1)
    use_reranker = st.checkbox("Use Cross-Encoder Reranker", value=True)
    st.caption(f"Reranker model: {settings.RERANKER_MODEL_NAME}")
    st.divider()
    st.subheader("LLM")
    st.write(f"Model: `{settings.LLM_MODEL_NAME}` • Temp: {settings.LLM_TEMPERATURE}")

# --- Upload area ---
st.markdown(f"**Upload PDFs (max {settings.MAX_UPLOAD_MB} MB total)**")
uploaded = st.file_uploader("Drop PDF files", type=["pdf"], accept_multiple_files=True)
total_size = sum([f.size for f in uploaded]) if uploaded else 0
if total_size > settings.MAX_UPLOAD_MB * 1024 * 1024:
    st.error("Total upload size exceeds limit. Please upload fewer/smaller files.")
    st.stop()

if uploaded:
    tmp_dir = tempfile.mkdtemp()
    paths = []
    for f in uploaded:
        out = os.path.join(tmp_dir, f.name)
        with open(out, "wb") as fh:
            fh.write(f.read())
        paths.append(out)

    with st.spinner("Ingesting documents (header/footer cleanup, OCR if needed, chunking)..."):
        docs = ingest_paths(paths)
        st.session_state.docs = docs
        st.success(f"Ingested {len(docs)} chunks from {len(paths)} file(s).")

    # Build / rebuild vectorstore for this session
    if st.session_state.docs:
        vs_dir = st.session_state.session_dir
        # clear previous
        if os.path.exists(vs_dir):
            shutil.rmtree(vs_dir, ignore_errors=True)
        os.makedirs(vs_dir, exist_ok=True)
        st.session_state.vectorstore = build_vectorstore(st.session_state.docs, vs_dir)

# --- Query / Summarize actions ---
if st.session_state.vectorstore and st.session_state.docs:
    dense_ret = get_dense_retriever(st.session_state.vectorstore, k=top_k)
    sparse_ret = get_sparse_retriever(st.session_state.docs, k=top_k)

    if mode == "Q&A":
        question = st.text_input("Ask a question about your uploaded documents")
        if question:
            fused = hybrid_search(question, dense_ret, sparse_ret, alpha=alpha, top_k=top_k)
            docs = [d for d,_ in fused]
            if use_reranker and fused:
                fused = rerank_cross_encoder(question, fused)
                docs = [d for d,_ in fused]

            qa = make_qa_chain()
            answer = qa.invoke({ "question": question, "docs": docs })

            st.subheader("Answer")
            st.write(answer)

            st.subheader("Citations & Context")
            for i, (doc, score) in enumerate(fused, 1):
                src = doc.metadata.get("source", "uploaded")
                part = doc.metadata.get("part", None)
                st.markdown(f"**{i}. {src}** (part {part}) • score: {score:.3f}")
                st.write(doc.page_content[:600] + ("..." if len(doc.page_content) > 600 else ""))
                st.markdown("---")
    else:
        if st.button("Summarize uploaded documents"):
            # simple: take top_k chunks as context by querying a generic prompt
            docs = st.session_state.docs[:top_k]
            summ = make_summarize_chain()
            summary = summ.invoke({ "docs": docs })
            st.subheader("Summary")
            st.write(summary)
            st.subheader("Context Sample")
            for i, doc in enumerate(docs, 1):
                src = doc.metadata.get("source","uploaded")
                st.markdown(f"**{i}. {src}** (part {doc.metadata.get('part')})")
                st.write(doc.page_content[:500] + ("..." if len(doc.page_content) > 500 else ""))
                st.markdown("---")
else:
    st.info("Upload PDFs to begin. The app builds a fresh session-specific vector store so each session has isolated context.")
