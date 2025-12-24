"""
Streamlit frontend for disaster tweet classification.
"""
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import streamlit as st

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.services.prediction_service import PredictionService
from shared.config import (
    APP_DESCRIPTION,
    APP_TITLE,
    DEFAULT_TEXT_HEIGHT,
    LAYOUT,
    MAX_TEXT_LENGTH,
    PAGE_ICON,
    PAGE_TITLE
)
from shared.constants import EXAMPLE_TWEETS

# Page configuration
st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT
)


# Load model with caching
@st.cache_resource
def get_prediction_service():
    """Load and cache the prediction service."""
    service = PredictionService()
    service.classifier.load_model()
    return service


# Initialize service
try:
    prediction_service = get_prediction_service()
    model_loaded = True
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.info("Please ensure the model is trained and saved in the models/ directory")
    model_loaded = False

# App UI
st.title(APP_TITLE)
st.write(APP_DESCRIPTION)

# Sidebar with examples
with st.sidebar:
    st.header("Example Tweets")
    st.write("Click to use an example:")

    for i, example in enumerate(EXAMPLE_TWEETS):
        if st.button(f"Example {i + 1}", key=f"example_{i}"):
            st.session_state.user_input = example

# Text input
user_input = st.text_area(
    "Enter tweet text here:",
    height=DEFAULT_TEXT_HEIGHT,
    max_chars=MAX_TEXT_LENGTH,
    value=st.session_state.get('user_input', ''),
    placeholder="Type or paste a tweet to classify..."
)

# Character counter
st.caption(f"Characters: {len(user_input)}/{MAX_TEXT_LENGTH}")
predict = st.button("Classify Tweet", type="primary", disabled=not model_loaded)

# Analyze button
if predict:
    # Base case: if user input is empty
    if not user_input or not user_input.strip():
        st.warning("Input your tweet text to proceed.")
    else:
        with st.spinner("Analyzing tweet..."):
            try:
                # Get prediction
                result = prediction_service.predict_tweet(user_input)

                if 'error' in result:
                    st.error(result['error'])
                else:
                    # Display results
                    st.subheader("Classification Results:")

                    # Create two columns
                    col1, col2 = st.columns(2)

                    with col1:
                        # Show classification with color coding
                        if result['is_disaster']:
                            st.error(f"🚨 **{result['label'].upper()}**")
                        else:
                            st.success(f"✅ **{result['label'].upper()}**")

                    with col2:
                        # Show confidence
                        st.metric("Confidence", result['confidence'])

                    # Show confidence bar
                    st.progress(result['score'])

                    # Additional info
                    with st.expander("Details"):
                        st.write(f"**Original text:** {result['original_text']}")
                        st.write(f"**Processed text:** {result['processed_text']}")
                        st.write(f"**Raw score:** {result['score']:.4f}")

            except Exception as e:
                st.error(f"Error during prediction: {e}")

# Footer
st.divider()
st.caption("Powered by TinyBERT | Built with Streamlit")

# Info section
with st.expander("ℹ️ About this app"):
    st.write("""
    This app classifies tweets as either **disaster-related** or **general** content.

    **How it works:**
    - Uses a fine-tuned TinyBERT model
    - Trained on disaster tweet dataset
    - Provides confidence scores for predictions

    **Use cases:**
    - Emergency response monitoring
    - Social media content filtering
    - Disaster alert systems
    """)

# Info section_2
with st.expander("ℹ️ About Author"):
    st.write("""
    Created by: Rudolf Jason Kwaria
    - GitHub: [RudolfJasonKwaria](https://github.com/RudolfJasonKwaria)
    - LinkedIn: [Rudolf Jason Kwaria](https://www.linkedin.com/in/rudolf-jason-kwaria/)
    """)
