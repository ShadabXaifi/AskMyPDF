from pathlib import Path

# ===========================
# Project Paths
# ===========================

BASE_DIR = Path(__file__).resolve().parent.parent

UPLOAD_DIR = BASE_DIR / "uploads"

VECTOR_DB_DIR = BASE_DIR / "vector_db"

# ===========================
# Gemini Models
# ===========================

CHAT_MODEL = "google_genai:gemini-3.5-flash"

EMBEDDING_MODEL = "gemini-embedding-2"

# ===========================
# Text Splitter Settings
# ===========================

CHUNK_SIZE = 1000

CHUNK_OVERLAP = 200

# ===========================
# Retrieval Settings
# ===========================

TOP_K_RESULTS = 4

SEARCH_TYPE = "mmr"

# ===========================
# LLM Settings
# ===========================

TEMPERATURE = 0