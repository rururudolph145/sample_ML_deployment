"""
Disaster tweet classifier using TinyBERT model.
"""
import sys
from pathlib import Path

import torch
from transformers import pipeline

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from scripts.s3_utils import download_s3_folder
from shared.config import (
    AWS_BUCKET_NAME,
    AWS_REGION,
    ID_TO_LABEL,
    LABEL_TO_ID,
    LOCAL_MODEL_PATH,
    S3_MODEL_PREFIX
)


class DisasterTweetClassifier:
    """Classifier for disaster tweets using fine-tuned TinyBERT model."""

    def __init__(self, model_path=None, device=None):
        """
        Initialize the disaster tweet classifier.

        Args:
            model_path (str or Path): Path to the fine-tuned model
            device (str): Device to run inference on ('cuda' or 'cpu')
        """
        self.model_path = model_path or LOCAL_MODEL_PATH

        # Auto-detect device if not specified
        if device is None:
            self.device = 0 if torch.cuda.is_available() else -1
        else:
            self.device = 0 if device == 'cuda' else -1

        self.classifier = None
        self.id_to_label = ID_TO_LABEL
        self.label_to_id = LABEL_TO_ID

    def load_model(self):
        """
        Load the text classification model.

        If model doesn't exist locally, attempts to download from S3.

        Returns:
            pipeline: Loaded classifier pipeline
        """
        if self.classifier is None:
            # Check if model exists locally
            if not Path(self.model_path).exists():
                print(f"Model not found at: {self.model_path}")
                print("Attempting to download model from S3...")

                try:
                    self._download_model_from_s3()
                except Exception as e:
                    raise RuntimeError(
                        f"Failed to download model from S3: {e}\n"
                        f"Please ensure:\n"
                        f"  1. AWS credentials are configured\n"
                        f"  2. S3 bucket '{AWS_BUCKET_NAME}' is accessible\n"
                        f"  3. Model files exist at "
                        f"s3://{AWS_BUCKET_NAME}/{S3_MODEL_PREFIX}/\n"
                        f"  4. A manifest file (files.txt) exists in the S3 path"
                    )

            print(f"Loading model from: {self.model_path}")
            print(f"Using device: {'cuda' if self.device == 0 else 'cpu'}")

            self.classifier = pipeline(
                'text-classification',
                model=str(self.model_path),
                device=self.device
            )
        return self.classifier

    def _download_model_from_s3(self):
        """Download model from S3 using scripts/s3_utils."""
        download_s3_folder(
            bucket_name=AWS_BUCKET_NAME,
            region_name=AWS_REGION,
            s3_folder=S3_MODEL_PREFIX,
            local_dir=str(self.model_path)
        )

    def predict(self, text):
        """
        Predict whether a tweet is disaster-related or general.

        Args:
            text (str): Tweet text to classify

        Returns:
            dict: Prediction results with label, score, and metadata
        """
        if self.classifier is None:
            self.load_model()

        # Run prediction
        result = self.classifier(text)[0]

        return {
            'label': result['label'],
            'score': result['score'],
            'confidence': f"{result['score']:.2%}",
            'is_disaster': result['label'] == 'disaster'
        }

    def predict_batch(self, texts):
        """
        Predict for multiple tweets at once.

        Args:
            texts (list): List of tweet texts

        Returns:
            list: List of prediction results
        """
        if self.classifier is None:
            self.load_model()

        results = self.classifier(texts)

        return [
            {
                'label': r['label'],
                'score': r['score'],
                'confidence': f"{r['score']:.2%}",
                'is_disaster': r['label'] == 'disaster'
            }
            for r in results
        ]
