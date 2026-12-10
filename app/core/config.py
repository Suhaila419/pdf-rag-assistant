from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

DATA_DIR = BASE_DIR / "data"

PDF_PATH = DATA_DIR / "Introduction_to_Python_Programming-WEB.pdf"


CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


EMBEDDING_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

TOP_K = 3

