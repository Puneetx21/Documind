# RAG Knowledge Chatbot

A lightweight Retrieval-Augmented Generation (RAG) chatbot using:
- FastAPI (backend API)
- Streamlit (chat UI)
- ChromaDB (vector database)
- Ollama (local LLM + embeddings)

This project is tuned for low-RAM systems with Ollama tiny model defaults.

## Project Structure

- chat_ui.py: Streamlit chat interface
- main.py: FastAPI endpoints (`/ask`, `/upload`, `/health`)
- ingest.py: file reading, chunking, embeddings, storage
- retriever.py: semantic retrieval from ChromaDB
- config.py: runtime configuration from environment variables
- documents/: uploaded or source knowledge files
- chroma_db/: persisted vector index
- .env: model and runtime tuning values

## Requirements

- Python 3.10+
- Ollama installed and running
- Models:
  - tinyllama
  - nomic-embed-text

Install models:

```powershell
ollama pull tinyllama
ollama pull nomic-embed-text
```

## Install Dependencies

Create and activate a virtual environment, then install packages:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Note: If you plan to ingest .docx files, install python-docx if not already available:

```powershell
pip install python-docx
```

## Configuration

Current low-RAM defaults are stored in .env:

- OLLAMA_MODEL=tinyllama
- EMBED_MODEL=nomic-embed-text
- TOP_K=2
- CHUNK_SIZE=350
- CHUNK_OVERLAP=40
- MAX_CONTEXT_CHARS=1800
- OLLAMA_NUM_CTX=1024
- OLLAMA_NUM_PREDICT=128
- OLLAMA_TEMPERATURE=0.2

You can tune these values for quality vs speed based on your machine.

## Run the Backend API

```powershell
.\.venv\Scripts\python.exe -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Health check:

```powershell
Invoke-WebRequest -UseBasicParsing http://127.0.0.1:8000/health
```

## Run the Chat UI

In a new terminal:

```powershell
.\.venv\Scripts\python.exe -m streamlit run chat_ui.py
```

Then open the local Streamlit URL shown in the terminal.

## Typical Workflow

1. Start Ollama service.
2. Start FastAPI backend.
3. Start Streamlit UI.
4. Upload documents from the sidebar.
5. Ask questions in chat.

## API Endpoints

- GET /health: service status and active model
- POST /upload: upload and ingest txt/pdf/docx
- POST /ask: ask question against retrieved context

## Troubleshooting

- Error: No module named chromadb
  - Install dependencies in the active venv: pip install -r requirements.txt

- Slow responses or timeouts on low RAM
  - Keep tinyllama in .env
  - Reduce TOP_K to 1
  - Reduce MAX_CONTEXT_CHARS and OLLAMA_NUM_PREDICT

- Empty answers
  - Ensure documents are uploaded/ingested
  - Verify chroma_db contains data

- Ollama connection issues
  - Ensure Ollama is installed and running
  - Confirm models are available using: ollama list
