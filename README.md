# Sentiment Classification Web App

A minimal sentiment classification app built with Streamlit and a pre-trained DistilBERT model.

## Project Structure

```
sample_ML_deployment/
├── app.py                  # Main Streamlit application
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── .gitignore             # Git ignore rules
├── src/                   # Source code
│   ├── __init__.py
│   ├── model.py           # Model loading and prediction
│   └── utils.py           # Utility functions
├── tests/                 # Test files
│   └── __init__.py
├── data/                  # Data directory (optional)
└── models/                # Saved models directory (optional)
```

## Local Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the app:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Deployment

### Streamlit Cloud (Recommended)

1. Push this repository to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Deploy by selecting your repository
5. Set the main file path to `app.py`

### Other Options

- **Heroku**: Add `Procfile` with `web: streamlit run app.py --server.port=$PORT`
- **Docker**: Create a Dockerfile with Python base image
- **AWS/GCP/Azure**: Deploy as a container or using their app services

## Features

- Real-time sentiment analysis
- Pre-trained DistilBERT model
- Simple, minimal interface
- Confidence scores
