#!/usr/bin/env python3
"""
Simple entry point to run the RAG app without package import issues
"""

import sys
import os

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))

# Now import and run the main app
from main import *

if __name__ == "__main__":
    # This will be handled by Streamlit
    pass
