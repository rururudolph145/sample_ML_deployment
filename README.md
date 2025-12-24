# Disaster Tweet Classification App

A machine learning application for classifying tweets as disaster-related or general content, built with TinyBERT and Streamlit in a monorepo structure.

## Overview

This app uses a fine-tuned TinyBERT model to classify tweets in real-time. The model is trained on disaster tweet datasets and can identify emergency-related content from regular tweets.

## Project Structure (Monorepo)

```
sample_ML_deployment/
├── backend/                    # Python backend services
│   ├── model/                 # ML model components
│   │   ├── classifier.py      # Main DisasterTweetClassifier class
│   │   └── __init__.py
│   ├── services/              # Business logic
│   │   ├── prediction_service.py  # Prediction service layer
│   │   └── __init__.py
│   └── utils/                 # Backend utilities
│       ├── preprocessing.py   # Text preprocessing
│       └── __init__.py
│
├── frontend/                   # Streamlit frontend
│   ├── app.py                 # Main Streamlit application
│   └── components/            # UI components
│
├── shared/                     # Shared utilities
│   ├── config.py              # Shared configuration
│   ├── constants.py           # Application constants
│   └── __init__.py
│
├── scripts/                    # Utility scripts
│   ├── train_model.py         # Model training script
│   ├── s3_utils.py            # S3 utilities (download/upload models)
│   └── __init__.py
│
├── models/                     # Saved models directory
│   └── tinybert_disaster_tweet/  # Fine-tuned model
│
├── data/                       # Data directory
├── tests/                      # Test files
├── prototype_notebook/         # Original Jupyter notebook
│
├── requirements.txt            # Python dependencies
├── run.sh                      # Run the Streamlit app
├── train.sh                    # Train the model
├── download_model.sh           # Download model from S3
└── README.md                   # This file
```

## Setup

### 1. Install Dependencies

```bash
# Create virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install requirements
pip install -r requirements.txt
```

### 2. Get the Model

You have two options:

**Option A: Train the model yourself**
```bash
./train.sh
# or
python scripts/train_model.py
```

**Option B: Download pre-trained model from S3** (if available)
```bash
./download_model.sh
# or
python scripts/s3_utils.py
```

## Running the App

### Development Mode

```bash
./run.sh
# or
streamlit run frontend/app.py
```

The app will open at `http://localhost:8501`

### Production Mode

```bash
streamlit run frontend/app.py --server.address=0.0.0.0 --server.port=8501
```

## Usage

1. Enter or paste a tweet in the text area
2. Click "Classify Tweet" button
3. View the classification result:
   - 🚨 **DISASTER** - Tweet is disaster-related
   - ✅ **GENERAL** - Regular tweet
4. Check the confidence score and details

## Model Details

- **Base Model**: TinyBERT (huawei-noah/TinyBert_General_4L_312D)
- **Task**: Binary text classification
- **Labels**: `disaster` (1) or `general` (0)
- **Training Data**: Twitter disaster tweets dataset
- **Accuracy**: ~80% on test set

## Development

### Backend (Python)

The backend is organized into:
- **Model**: ML model loading and inference
- **Services**: Business logic layer
- **Utils**: Preprocessing and utilities

### Frontend (Streamlit)

Simple and intuitive Streamlit interface with:
- Text input for tweets
- Example tweets in sidebar
- Real-time classification
- Confidence visualization

### Shared

Common configuration and constants used across backend and frontend.

## Training

The training script (`scripts/train_model.py`) implements the full pipeline:

1. Load dataset from URL
2. Tokenize with TinyBERT tokenizer
3. Fine-tune model (3 epochs)
4. Save to `models/tinybert_disaster_tweet/`

Training takes ~2-3 minutes on CPU.

## Deployment

### Streamlit Cloud (Easiest)

1. Push to GitHub
2. Visit [share.streamlit.io](https://share.streamlit.io)
3. Connect your repo
4. Set main file: `frontend/app.py`
5. Add model files or train on deploy

### Docker

```dockerfile
FROM python:3.12
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "frontend/app.py", "--server.address=0.0.0.0"]
```

### AWS/Cloud

- Deploy as container service
- Store model in S3
- Use download script on startup

## Features

- ✅ Real-time tweet classification
- ✅ TinyBERT model (fast inference)
- ✅ Confidence scores
- ✅ Example tweets
- ✅ Text preprocessing
- ✅ Monorepo structure
- ✅ Clean separation of concerns
- ✅ Easy to extend and maintain
