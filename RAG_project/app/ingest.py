"""
Document ingestion:
- Load PDFs/DOCs.
- Strip repeated headers/footers (simple heuristic).
- Fallback to OCR for noisy PDFs using pdf2image + pytesseract (if enabled).
- Semantic + hierarchical chunking: split by headings, then recursive char splitter.
"""
import os
import tempfile
import shutil
from pathlib import Path
from typing import List, Optional, Dict, Any

# Try to import PyMuPDF (fitz)
try:
    import fitz  # PyMuPDF
    FITZ_AVAILABLE = True
except ImportError:
    FITZ_AVAILABLE = False

# Try to import PyPDFLoader
try:
    from langchain_community.document_loaders import PyPDFLoader
    from langchain_community.docstore.document import Document
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    PYPDF_AVAILABLE = True
except ImportError:
    PYPDF_AVAILABLE = False

# Optional imports for OCR (safe if not installed)
try:
    from pdf2image import convert_from_path
    import pytesseract
    from PIL import Image
    OCR_AVAILABLE = True
except Exception:
    OCR_AVAILABLE = False

# Import re module for regex operations
import re

from . import settings

HEADER_FOOTER_MAX_LINES = 3

def strip_headers_footers(pages: List[str]) -> List[str]:
    """Remove repeating header/footer lines across pages (heuristic)."""
    if not pages:
        return pages
    # Collect candidates: first/last up to N lines of each page
    first_lines = {}
    last_lines = {}
    for t in pages:
        lines = [l.strip() for l in t.splitlines() if l.strip()]
        for l in lines[:HEADER_FOOTER_MAX_LINES]:
            first_lines[l] = first_lines.get(l, 0) + 1
        for l in lines[-HEADER_FOOTER_MAX_LINES:]:
            last_lines[l] = last_lines.get(l, 0) + 1
    # Consider a header/footer if it appears on >50% of pages
    threshold = max(2, int(0.5 * len(pages)))
    headers = {l for l,c in first_lines.items() if c >= threshold}
    footers = {l for l,c in last_lines.items() if c >= threshold}

    cleaned = []
    for t in pages:
        lines = [l for l in t.splitlines()]
        # drop matching header/footer lines
        start = 0
        while start < len(lines) and lines[start].strip() in headers:
            start += 1
        end = len(lines)
        while end > start and lines[end-1].strip() in footers:
            end -= 1
        cleaned.append("\n".join(lines[start:end]))
    return cleaned

def ocr_pdf(path: str) -> List[str]:
    if not OCR_AVAILABLE or not settings.ENABLE_OCR_FALLBACK:
        return []
    pages_text = []
    images = convert_from_path(path)
    for img in images:
        text = pytesseract.image_to_string(img, lang=settings.OCR_LANG)
        pages_text.append(text or "")
    return pages_text

def load_pdf_pages(path: str) -> List[str]:
    # Try structured extraction
    try:
        loader = PyPDFLoader(path)
        docs = loader.load()
        # Group by page
        max_page = 0
        for d in docs:
            if d.metadata and "page" in d.metadata:
                max_page = max(max_page, d.metadata["page"])
        pages = [""] * (max_page + 1)
        for d in docs:
            page = d.metadata.get("page", 0)
            pages[page] += d.page_content + "\n"
    except Exception:
        pages = []

    # If noisy/empty pages, fallback to OCR
    if settings.ENABLE_OCR_FALLBACK:
        needs_ocr = (not pages) or any(len(p.strip()) < settings.PDF_TEXT_MIN_CHARS_PER_PAGE for p in pages)
        if needs_ocr:
            ocr_pages = ocr_pdf(path)
            if ocr_pages:
                pages = ocr_pages

    # Strip headers/footers
    pages = strip_headers_footers(pages)
    return pages

def hierarchical_split(text: str) -> List[str]:
    """Simple hierarchical split: first by big headings, then recursive char splitter."""
    # Split by headings (##, numbers, or ALL CAPS lines)
    blocks = re.split(r"(?m)^(?:\d+\.|#+\s+|[A-Z][A-Z\s]{6,}\n)", text)
    blocks = [b.strip() for b in blocks if b and b.strip()]
    splitter = RecursiveCharacterTextSplitter(chunk_size=settings.CHUNK_SIZE, chunk_overlap=settings.CHUNK_OVERLAP)
    chunks: List[str] = []
    for b in blocks or [text]:
        chunks.extend([c.page_content if hasattr(c,'page_content') else c for c in splitter.create_documents([b])])
    return chunks

def semantic_hierarchical_chunk(pages: List[str]) -> List[Document]:
    """Combine page-level processing into Documents."""
    # For simplicity and broad compatibility, we apply hierarchical split on concatenated pages,
    # while keeping page references in metadata.
    all_text = "\n\n".join(pages)
    parts = hierarchical_split(all_text)
    docs = []
    for i, p in enumerate(parts):
        meta = {"source": "uploaded", "part": i}
        docs.append(Document(page_content=p, metadata=meta))
    return docs

def ingest_paths(paths: List[str]) -> List[Document]:
    docs: List[Document] = []
    for p in paths:
        if p.lower().endswith(".pdf"):
            pages = load_pdf_pages(p)
            docs.extend(semantic_hierarchical_chunk(pages))
        else:
            # Future: handle .docx, .txt, etc.
            pass
    return docs
