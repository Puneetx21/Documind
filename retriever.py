import chromadb
import ollama
from config import CHROMA_PATH, COLLECTION_NAME, EMBED_MODEL, TOP_K

client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection(COLLECTION_NAME)

def get_embedding(text: str) -> list[float]:
    response = ollama.embeddings(model=EMBED_MODEL, prompt=text)
    return response["embedding"]

def retrieve(query: str, top_k: int = TOP_K) -> dict:
    if collection.count() == 0:
        return {"context": "", "sources": []}
    query_embedding = get_embedding(query)
    results = collection.query(query_embeddings=[query_embedding], n_results=top_k)
    context = "\n\n".join(results["documents"][0])
    sources = list(set(m["source"] for m in results["metadatas"][0]))
    return {"context": context, "sources": sources}