from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ollama
from pathlib import Path
from retriever import retrieve
from ingest import ingest_file
from config import (
    OLLAMA_MODEL,
    MAX_CONTEXT_CHARS,
    OLLAMA_NUM_CTX,
    OLLAMA_NUM_PREDICT,
    OLLAMA_TEMPERATURE,
)

app = FastAPI(title="KB Assistant", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

PROMPT = """You are a Knowledge Base Assistant.
Answer ONLY using the context below. If the answer is not found, say exactly:
"Information not available in the provided documents."

Context:
{context}

Question: {question}
Answer:"""

class QueryRequest(BaseModel):
    question: str

@app.post("/ask")
def ask(request: QueryRequest):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    result = retrieve(request.question)
    if not result["context"]:
        return {
            "answer": "Information not available in the provided documents.",
            "sources": [],
            "context_used": ""
        }
    # Keep prompt size small so tiny models can respond reliably on low RAM.
    context = result["context"][:MAX_CONTEXT_CHARS]
    prompt = PROMPT.format(context=context, question=request.question)
    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={
            "num_ctx": OLLAMA_NUM_CTX,
            "num_predict": OLLAMA_NUM_PREDICT,
            "temperature": OLLAMA_TEMPERATURE,
        },
    )
    return {
        "answer": response["message"]["content"],
        "sources": result["sources"],
        "context_used": result["context"]
    }

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    if Path(file.filename).suffix.lower() not in {".txt", ".pdf", ".docx"}:
        raise HTTPException(status_code=400, detail="Only .txt and .pdf and .docx files allowed")
    save_path = Path("documents") / file.filename
    with open(save_path, "wb") as f:
        f.write(await file.read())
    ingest_file(save_path)
    return {"message": f"'{file.filename}' uploaded and ingested successfully"}

@app.get("/health")
def health():
    return {"status": "ok", "model": OLLAMA_MODEL}