from fastapi import FastAPI
from typing import List

app = FastAPI()

@app.get("/query")
async def query(question: str = "What is the capital of France?"):
    """Return a static mock response representing a hybrid FAISS + Neo4j RAG result."""
    # In a real implementation, you would query a vector store (FAISS) and a knowledge graph (Neo4j).
    mock_results = {
        "question": question,
        "answer": "Paris is the capital of France.",
        "sources": [
            {"type": "FAISS", "doc_id": "doc123", "score": 0.97},
            {"type": "Neo4j", "node_id": "node456", "relationship": "capital_of"}
        ]
    }
    return mock_results
