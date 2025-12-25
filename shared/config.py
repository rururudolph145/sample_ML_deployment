"""
Shared configuration for disaster tweet classification app.
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
DATA_DIR = PROJECT_ROOT / "data"

# Model configuration
MODEL_NAME = "huawei-noah/TinyBert_General_4L_312D"
LOCAL_MODEL_PATH = MODELS_DIR / "tinybert_disaster_tweet"
MAX_SEQUENCE_LENGTH = 100

# Label mapping
ID_TO_LABEL = {0: "general", 1: "disaster"}
LABEL_TO_ID = {"general": 0, "disaster": 1}

# App configuration
APP_TITLE = "Disaster Tweet Classification"
APP_DESCRIPTION = "Classify tweets as disaster-related or general"

# Input constraints
MAX_TEXT_LENGTH = 280  # Twitter's character limit
DEFAULT_TEXT_HEIGHT = 100

# Streamlit configuration
PAGE_TITLE = "Disaster Tweet Classifier"
PAGE_ICON = "🚨"
LAYOUT = "centered"

# AWS Configuration
AWS_BUCKET_NAME = os.getenv("AWS_BUCKET_NAME", "test-jason-20251222")
AWS_REGION = os.getenv("AWS_DEFAULT_REGION", "ap-northeast-1")
S3_MODEL_PREFIX = os.getenv("S3_MODEL_PREFIX", "ml-models/tinybert_disaster_tweet")
