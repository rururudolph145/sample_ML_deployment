"""
Main Streamlit application for sentiment classification
"""
import streamlit as st
from src.model import SentimentClassifier
from src.utils import validate_input, format_result
import config

# Page configuration
st.set_page_config(
    page_title=config.PAGE_TITLE,
    page_icon=config.PAGE_ICON,
    layout=config.LAYOUT
)

# Load model with caching
@st.cache_resource
def get_classifier():
    classifier = SentimentClassifier(model_name=config.MODEL_NAME)
    classifier.load_model()
    return classifier

# Initialize
classifier = get_classifier()

# App UI
st.title(config.APP_TITLE)
st.write(config.APP_DESCRIPTION)

# Text input
user_input = st.text_area(
    "Enter text here:",
    height=config.DEFAULT_TEXT_HEIGHT,
    max_chars=config.MAX_TEXT_LENGTH
)

# Analyze button
if st.button("Analyze Sentiment", type="primary"):
    is_valid, error_message = validate_input(user_input)

    if is_valid:
        with st.spinner("Analyzing..."):
            # Get prediction
            prediction = classifier.predict(user_input)
            result = format_result(prediction)

            # Display results
            st.subheader("Results:")

            # Show sentiment with color coding
            if result['sentiment'] == "POSITIVE":
                st.success(f"Sentiment: {result['sentiment']}")
            else:
                st.error(f"Sentiment: {result['sentiment']}")

            st.metric("Confidence", result['display_confidence'])
    else:
        st.warning(error_message)

# Footer
st.divider()
st.caption("Powered by DistilBERT | Built with Streamlit")
