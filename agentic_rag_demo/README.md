# Enterprise Agentic RAG Demo

This demo provides a minimal FastAPI service that simulates a hybrid retrieval‑augmented generation pipeline described in the resume.

## Run Locally
```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

## API
- `GET /query?question=<your_question>` – Returns a static mock answer with source metadata from a fake FAISS vector store and a Neo4j knowledge graph.

## Docker
```bash
# Build the image
docker build -t agentic-rag-demo .
# Run the container
docker run -p 8000:8000 agentic-rag-demo
```
