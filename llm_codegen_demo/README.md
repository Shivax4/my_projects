# LLM Code Generation Engine Demo

This demo provides a minimal FastAPI service that simulates an autonomous code‑generation platform described in the resume.

## Run Locally
```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
uvicorn app:app --reload
```

## API
- `GET /generate?prompt=<your_prompt>` – Returns a static dummy code snippet. In a real system this endpoint would forward the prompt to a vLLM model and return generated code.

## Docker
```bash
# Build the image
docker build -t llm-codegen-demo .

# Run the container
docker run -p 8000:8000 llm-codegen-demo
```
