from fastapi import FastAPI

app = FastAPI()

@app.get("/predict")
async def predict(image_url: str = "https://example.com/sample.jpg"):
    """Return a static dummy prediction for a placeholder image classifier.
    In a real implementation this endpoint would load a TFLite model and run inference.
    """
    # Dummy classes
    classes = ["cat", "dog", "bird", "car"]
    # Return a random selection (here just the first for simplicity)
    return {"image_url": image_url, "prediction": classes[0]}
