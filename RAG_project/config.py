"""
Configuration file for RAG Project
Centralizes all paths and settings for better organization
"""

import os
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).parent

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
TEMP_DATA_DIR = DATA_DIR / "temp"

# Temporary and generated files
TEMP_DIR = PROJECT_ROOT / "temp"
UPLOADS_DIR = PROJECT_ROOT / "uploads"
SESSIONS_DIR = PROJECT_ROOT / "sessions"
LOGS_DIR = PROJECT_ROOT / "logs"
CACHE_DIR = PROJECT_ROOT / "cache"

# Store directories (for vector databases)
STORE_DIR = PROJECT_ROOT / "store"
CHROMA_DB_DIR = STORE_DIR / "chroma_db"
SESSION_CHROMA_DIR = STORE_DIR / "session_chroma"

# External dependencies (not in Git)
EXTERNAL_DIR = PROJECT_ROOT / "external"
POPPLER_DIR = EXTERNAL_DIR / "poppler-23.11.0"
TESSERACT_EXE = EXTERNAL_DIR / "tesseract.exe"

# Create directories if they don't exist
def ensure_directories():
    """Create all necessary directories if they don't exist"""
    directories = [
        DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, TEMP_DATA_DIR,
        TEMP_DIR, UPLOADS_DIR, SESSIONS_DIR, LOGS_DIR, CACHE_DIR,
        STORE_DIR, CHROMA_DB_DIR, SESSION_CHROMA_DIR, EXTERNAL_DIR
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

# Call this when the module is imported
ensure_directories()

# Export paths as strings for compatibility with existing code
VECTOR_STORE_DIR = str(CHROMA_DB_DIR)
SESSION_VECTOR_DIR = str(SESSION_CHROMA_DIR)
