"""
FastAPI application for disaster tweet classification.
"""
import sys
import time
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import uvicorn
from fastapi import FastAPI

from backend.services.prediction_service import PredictionService
from scripts.data_model import NLPDataInput, NLPDataOutput

app = FastAPI()


def get_prediction_service():
    """Load and cache the prediction service."""
    service = PredictionService()
    service.classifier.load_model()
    return service


prediction_service = get_prediction_service()


@app.get("/")
def read_root():
    """Health check endpoint."""
    return "API is working fine."


@app.post("/api/v1/disaster_tweet_classification")
def disaster_classifier(data: NLPDataInput):
    """
    Classify tweets as disaster-related or general.

    Args:
        data: Input containing list of texts and user_id

    Returns:
        NLPDataOutput with labels, confidence scores, and inference time
    """
    start_time = time.time()
    pred = prediction_service.predict_batch(data.text)
    label = [o["label"] for o in pred]
    confidence = [float(o["score"]) for o in pred]
    inference_time_ms = int((time.time() - start_time) * 1000)

    output = NLPDataOutput(
        text=data.text,
        label=label,
        confidence=confidence,
        prediction_time=inference_time_ms
    )
    return output


if __name__ == "__main__":
    uvicorn.run(app="app:app", port=8000, reload=True)
