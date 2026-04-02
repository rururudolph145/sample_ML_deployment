"""
Streamlit frontend for disaster tweet classification (API version).
"""
import os
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import requests
import streamlit as st

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from shared.config import (
    APP_DESCRIPTION,
    APP_TITLE,
    DEFAULT_TEXT_HEIGHT,
    LAYOUT,
    MAX_TEXT_LENGTH,
    PAGE_ICON,
    PAGE_TITLE,
)

# Page configuration
st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout=LAYOUT)

# Define the API endpoint

API_ENDPOINT = os.getenv(
    "API_ENDPOINT",
    "http://localhost:8000/api/v1/"
)

HEADERS = {"Content-Type": "application/json"}

# App UI
st.title(APP_TITLE)
st.write(APP_DESCRIPTION)
st.write("This app is using API")

# Initialize session state for number of tweet inputs
if "num_tweets" not in st.session_state:
    st.session_state.num_tweets = 1

# Add/remove tweet buttons
col1, col2, _ = st.columns([1, 1, 3])
with col1:
    if st.button("+ Add tweet"):
        st.session_state.num_tweets += 1
with col2:
    if st.button("- Less tweet", disabled=st.session_state.num_tweets == 1):
        st.session_state.num_tweets -= 1

# Create input fields for each tweet
texts = []
for i in range(st.session_state.num_tweets):
    tweet = st.text_area(
        f"Tweet {i + 1}:",
        key=f"tweet_{i}",
        height=DEFAULT_TEXT_HEIGHT,
        max_chars=MAX_TEXT_LENGTH,
        placeholder="Type or paste a tweet to classify...",
    )
    st.caption(f"Characters: {len(tweet)}/{MAX_TEXT_LENGTH}")
    if tweet.strip():
        texts.append(tweet.strip())

# Show count of tweets entered
if texts:
    st.caption(f"{len(texts)} tweet(s) entered")

user_id = st.text_input(
    "Enter user ID:", value=st.session_state.get("user_id", ""), placeholder="user@agc.com"
)

data = {"text": texts, "user_id": user_id}
model_api = "disaster_tweet_classification"

predict = st.button(
    "Classify Tweet", type="primary", disabled=len(texts) == 0 or not user_id.strip()
)

if predict:
    with st.spinner("Analyzing tweet..."):
        try:
            payload = json.dumps(data)
            response = requests.post(API_ENDPOINT + model_api, headers=HEADERS, data=payload)
            result = response.json()

            st.subheader("Classification Results:")

            for i, text in enumerate(result["text"]):
                st.write(f"**Tweet {i + 1}:** {text}")
                label = result["label"][i]
                confidence = result["confidence"][i]

                # Create two columns for label and confidence
                col1, col2 = st.columns(2)

                with col1:
                    if label == "disaster":
                        st.error(f"🚨 **{label.upper()}**")
                    else:
                        st.success(f"✅ **{label.upper()}**")

                with col2:
                    st.metric("Confidence", f"{confidence:.2%}")

                # Show confidence bar
                st.progress(confidence)
                st.divider()

            # Calculation details
            with st.expander("Calculation Details"):
                st.write(f"**Number of tweets:** {len(result['text'])}")
                st.write(f"**Inference time:** {result['prediction_time']} ms")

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
