import chromadb
import ollama
from pypdf import PdfReader
from pathlib import Path
from uuid import uuid4
from config import CHROMA_PATH, COLLECTION_NAME, EMBED_MODEL, CHUNK_SIZE, CHUNK_OVERLAP
from docx import Document as DocxDocument

client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(COLLECTION_NAME)

def get_embedding(text: str) -> list[float]:
    response = ollama.embeddings(model=EMBED_MODEL, prompt=text)
    return response["embedding"]

def chunk_text(text: str) -> list[str]:
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + CHUNK_SIZE].strip())
        start += CHUNK_SIZE - CHUNK_OVERLAP
    return [c for c in chunks if len(c) > 50]

def read_file(path: Path) -> str:
    if path.suffix == ".pdf":
        reader = PdfReader(str(path))
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    elif path.suffix == ".docx":
        doc = DocxDocument(str(path))
        return "\n".join(para.text for para in doc.paragraphs if para.text.strip())
    else:  # .txt
        try:
            return path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            return path.read_text(encoding="latin-1")

def ingest_file(path: Path):
    text = read_file(path)
    chunks = chunk_text(text)
    if not chunks:
        print(f"⚠ No content in {path.name}")
        return
    print(f"Embedding {len(chunks)} chunks from {path.name}...")
    embeddings = [get_embedding(chunk) for chunk in chunks]
    ids = [f"{path.stem}_{uuid4().hex[:8]}" for _ in chunks]
    metadatas = [{"source": path.name, "chunk": i} for i in range(len(chunks))]
    collection.add(documents=chunks, embeddings=embeddings, ids=ids, metadatas=metadatas)
    print(f"✅ Ingested {path.name} — {len(chunks)} chunks stored")

def ingest_all(folder: str = "./documents"):
    files = (list(Path(folder).glob("*.txt")) +
             list(Path(folder).glob("*.pdf")) +
             list(Path(folder).glob("*.docx")))

if __name__ == "__main__":
    ingest_all()