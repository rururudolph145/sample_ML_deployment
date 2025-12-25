"""
Text preprocessing utilities for tweets
"""

import re


def clean_text(text):
    """
    Clean tweet text by removing extra whitespace and normalizing

    Args:
        text (str): Raw text

    Returns:
        str: Cleaned text
    """
    # Remove extra whitespace
    text = " ".join(text.split())

    # Remove multiple spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def preprocess_tweet(text):
    """
    Preprocess tweet text for model input

    Args:
        text (str): Raw tweet text

    Returns:
        str: Preprocessed text
    """
    # Basic cleaning
    text = clean_text(text)

    # Note: We keep URLs, mentions, and hashtags as they may contain
    # useful information for disaster classification

    return text
