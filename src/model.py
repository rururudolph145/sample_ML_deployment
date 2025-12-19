"""
Model loading and prediction functions
"""
from transformers import pipeline


class SentimentClassifier:
    def __init__(self, model_name="distilbert-base-uncased-finetuned-sst-2-english"):
        """Initialize the sentiment classifier with a pre-trained model"""
        self.model_name = model_name
        self.classifier = None

    def load_model(self):
        """Load the sentiment analysis model"""
        if self.classifier is None:
            self.classifier = pipeline("sentiment-analysis", model=self.model_name)
        return self.classifier

    def predict(self, text):
        """
        Predict sentiment for given text

        Args:
            text (str): Input text to analyze

        Returns:
            dict: Prediction results with label and score
        """
        if self.classifier is None:
            self.load_model()

        result = self.classifier(text)[0]
        return {
            'label': result['label'],
            'score': result['score'],
            'confidence': f"{result['score']:.2%}"
        }
