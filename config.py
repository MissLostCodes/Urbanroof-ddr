"""
Global configuration file.
"""

import os
from dotenv import load_dotenv

load_dotenv()

class Config:

    # Gemini API
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    # Embedding model
    EMBEDDING_MODEL = "models/gemini-embedding-2-preview"

    # chat model
    GEMINI_MODEL=os.getenv("GEMINI_MODEL")

    # Paths
    INSPECTION_REPORT = "data/inspection_report.pdf"
    THERMAL_REPORT = "data/thermal_report.pdf"

    IMAGE_OUTPUT = "extracted/images/"
    TEXT_CHUNKS = "extracted/text_chunks.json"

    VECTOR_DB_PATH = "extracted/faiss.index"

    OUTPUT_REPORT = "output/final_ddr.md"