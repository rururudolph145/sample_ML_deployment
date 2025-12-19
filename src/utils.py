"""
Utility functions for the app
"""


def validate_input(text):
    """
    Validate user input text

    Args:
        text (str): Input text to validate

    Returns:
        tuple: (is_valid, error_message)
    """
    if not text or text.strip() == "":
        return False, "Please enter some text to analyze"

    if len(text) > 5000:
        return False, "Text is too long. Please limit to 5000 characters"

    return True, ""


def format_result(prediction):
    """
    Format prediction result for display

    Args:
        prediction (dict): Prediction results

    Returns:
        dict: Formatted results
    """
    return {
        'sentiment': prediction['label'],
        'confidence': prediction['score'],
        'display_confidence': prediction['confidence']
    }
