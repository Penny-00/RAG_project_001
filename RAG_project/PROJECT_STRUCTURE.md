# RAG Project Structure

This document explains the organized structure of the RAG project and what should/shouldn't be committed to Git.

## 📁 Directory Structure

```
RAG_project/
├── app/                    # ✅ Source code (commit to Git)
│   ├── __init__.py
│   ├── chain.py
│   ├── ingest.py
│   ├── main.py
│   ├── prompts.py
│   ├── retriever.py
│   └── settings.py
├── data/                   # ❌ Data files (don't commit to Git)
│   ├── raw/               # Raw uploaded documents
│   ├── processed/          # Processed document chunks
│   └── temp/               # Temporary processing files
├── external/               # ❌ External dependencies (don't commit to Git)
│   ├── poppler-23.11.0/   # PDF processing tools
│   └── tesseract.exe      # OCR tool
├── store/                  # ❌ Vector databases (don't commit to Git)
│   ├── chroma_db/         # Main vector store
│   └── session_chroma/     # Session-specific vector stores
├── temp/                   # ❌ Temporary files (don't commit to Git)
├── uploads/                # ❌ User uploads (don't commit to Git)
├── sessions/               # ❌ Session data (don't commit to Git)
├── logs/                   # ❌ Log files (don't commit to Git)
├── cache/                  # ❌ Cache files (don't commit to Git)
├── .gitignore             # ✅ Git ignore rules (commit to Git)
├── .env                   # ❌ Environment variables (don't commit to Git)
├── config.py              # ✅ Configuration (commit to Git)
├── requirements.txt        # ✅ Dependencies (commit to Git)
├── README.md              # ✅ Documentation (commit to Git)
├── run_app.py             # ✅ Main runner (commit to Git)
├── streamlit_app.py       # ✅ Streamlit app (commit to Git)
└── setup_permanent_path.bat # ✅ Setup script (commit to Git)
```

## 🔒 Git Strategy

### ✅ Commit to Git (Source Code & Configuration)
- **Source code**: All Python files in `app/` directory
- **Configuration**: `config.py`, `requirements.txt`
- **Documentation**: `README.md`, `PROJECT_STRUCTURE.md`
- **Scripts**: `run_app.py`, `streamlit_app.py`, `setup_permanent_path.bat`
- **Git files**: `.gitignore`

### ❌ Don't Commit to Git (Generated & Temporary)
- **Data files**: `data/` directory contents
- **External tools**: `external/` directory (poppler, tesseract)
- **Vector stores**: `store/` directory (Chroma databases)
- **Temporary files**: `temp/`, `uploads/`, `sessions/`, `logs/`, `cache/`
- **Environment**: `.env` file (contains API keys)

## 🚀 Benefits of This Structure

1. **Clean Git History**: Only source code and configuration are tracked
2. **Easy Collaboration**: Team members can clone and run without large binary files
3. **Organized Development**: Clear separation of concerns
4. **Scalable**: Easy to add new data types or external tools
5. **Portable**: Can easily move between environments

## 📋 Setup Instructions

1. **Clone the repository** (only source code will be downloaded)
2. **Install dependencies**: `pip install -r requirements.txt`
3. **Download external tools** (poppler, tesseract) to `external/` directory
4. **Set up environment**: Copy `.env.example` to `.env` and add your API keys
5. **Run the app**: `python run_app.py`

## 🔧 Configuration

The `config.py` file centralizes all path configurations. Update `app/settings.py` to use these paths:

```python
from .. import config

VECTOR_STORE_DIR = config.VECTOR_STORE_DIR
SESSION_VECTOR_DIR = config.SESSION_VECTOR_DIR
```

## 📝 Adding New Features

- **New source code**: Add to `app/` directory
- **New data types**: Add to `data/` directory
- **New external tools**: Add to `external/` directory
- **New temporary files**: Add to appropriate temp directory
- **Update `.gitignore`**: Add new patterns for generated files
