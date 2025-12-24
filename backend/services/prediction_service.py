"""
Service layer for tweet predictions.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from backend.model.classifier import DisasterTweetClassifier
from backend.utils.preprocessing import preprocess_tweet


class PredictionService:
    """Service for handling tweet predictions with preprocessing."""

    def __init__(self, model_path=None, device=None):
        """
        Initialize prediction service.

        Args:
            model_path (str or Path): Path to model
            device (str): Device for inference
        """
        self.classifier = DisasterTweetClassifier(model_path, device)

    def predict_tweet(self, text, preprocess=True):
        """
        Predict disaster classification for a tweet.

        Args:
            text (str): Tweet text
            preprocess (bool): Whether to preprocess the text

        Returns:
            dict: Prediction results with additional metadata
        """
        # Validate input
        if not text or not text.strip():
            return {
                'error': 'Empty text provided',
                'label': None,
                'score': 0.0
            }

        # Preprocess if requested
        processed_text = preprocess_tweet(text) if preprocess else text

        # Get prediction
        result = self.classifier.predict(processed_text)

        # Add original text to result
        result['original_text'] = text
        result['processed_text'] = processed_text

        return result

    def predict_batch(self, texts, preprocess=True):
        """
        Predict for multiple tweets.

        Args:
            texts (list): List of tweet texts
            preprocess (bool): Whether to preprocess texts

        Returns:
            list: Prediction results
        """
        if preprocess:
            processed_texts = [preprocess_tweet(t) for t in texts]
        else:
            processed_texts = texts

        results = self.classifier.predict_batch(processed_texts)

        # Add original texts
        for i, result in enumerate(results):
            result['original_text'] = texts[i]
            result['processed_text'] = processed_texts[i]

        return results
