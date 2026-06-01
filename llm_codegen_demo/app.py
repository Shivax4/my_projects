from fastapi import FastAPI

app = FastAPI()

@app.get("/generate")
async def generate_code(prompt: str = "def hello():\n    return \"Hello, World!\""):
    """Return a static dummy code snippet as a placeholder for a real LLM engine."""
    return {"prompt": prompt, "code": "def hello():\n    return \"Hello, World!\""}
