# =========================
# LLM CONFIG
# =========================


OLLAMA_MODEL = "gemma:2b"


GEMINI_MODEL = "gemini-2.5-flash-lite"



# =========================
# EMBEDDING CONFIG
# =========================


OLLAMA_EMBEDDING_MODEL = "nomic-embed-text"


GEMINI_EMBEDDING_MODEL = "models/gemini-embedding-001"



# =========================
# VECTOR DATABASE
# =========================


VECTOR_DB_PATH = "./vectorstore"


UPLOAD_FOLDER="./uploads"



# =========================
# CHUNK SIZE
# =========================


SUMMARY_CHUNK_SIZE = 800


EXPLANATION_CHUNK_SIZE = 600


SHORT_CHUNK_SIZE = 300



# =========================
# RETRIEVAL
# =========================


SUMMARY_TOP_K = 6


EXPLANATION_TOP_K = 4


SHORT_TOP_K = 2
