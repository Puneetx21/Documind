# import os
# from dotenv import load_dotenv
#
# os.environ["ANONYMIZED_TELEMETRY"] = "False"
# load_dotenv()
#
# CHROMA_PATH = "./chroma_db"
# COLLECTION_NAME = "knowledge_base"
# OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "tinyllama")
# EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")
# CHUNK_SIZE = 500
# CHUNK_OVERLAP = 50
# TOP_K = 3

import os
from dotenv import load_dotenv

# Disable ChromaDB telemetry (fixes your earlier error)
os.environ["ANONYMIZED_TELEMETRY"] = "False"

# Load environment variables from .env
load_dotenv()

# Paths
CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma_db")

# Collection
COLLECTION_NAME = os.getenv("COLLECTION_NAME", "knowledge_base")

# Models (Ollama)
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "tinyllama")
EMBED_MODEL = os.getenv("EMBED_MODEL", "nomic-embed-text")

# RAG Settings
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 350))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 40))
TOP_K = int(os.getenv("TOP_K", 2))

# Tiny-model friendly response limits
MAX_CONTEXT_CHARS = int(os.getenv("MAX_CONTEXT_CHARS", 1800))

# Ollama generation options (kept small for low RAM)
OLLAMA_NUM_CTX = int(os.getenv("OLLAMA_NUM_CTX", 1024))
OLLAMA_NUM_PREDICT = int(os.getenv("OLLAMA_NUM_PREDICT", 128))
OLLAMA_TEMPERATURE = float(os.getenv("OLLAMA_TEMPERATURE", 0.2))