"""
Configuration settings for the sentiment classification app
"""

# Model configuration
MODEL_NAME = "distilbert-base-uncased-finetuned-sst-2-english"

# App configuration
APP_TITLE = "Sentiment Classification App"
APP_DESCRIPTION = "Enter text to analyze its sentiment"

# Input constraints
MAX_TEXT_LENGTH = 5000
DEFAULT_TEXT_HEIGHT = 150

# Streamlit configuration
PAGE_TITLE = "Sentiment Analysis"
PAGE_ICON = "🎭"
LAYOUT = "centered"
