# Quick Start Guide

## Get Started in 3 Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Train the Model (or download if available)

```bash
# Option A: Train from scratch (~3 minutes on CPU)
./train.sh

# Option B: Download from S3 (if you have credentials)
./download_model.sh
```

### 3. Run the App

```bash
./run.sh
```

Visit `http://localhost:8501` in your browser.

## Project Overview

This is a **monorepo** structure with:

```
├── backend/        → Python ML services (model, prediction service, utils)
├── frontend/       → Streamlit UI
├── shared/         → Common config and constants
├── scripts/        → Training and deployment scripts
├── models/         → Saved ML models
└── data/           → Datasets
```

## Key Features

- **Disaster Tweet Classification**: Classify tweets as disaster-related or general
- **TinyBERT Model**: Fast, efficient transformer model
- **Streamlit Frontend**: Clean, responsive UI
- **Monorepo Structure**: Organized codebase with clear separation
- **Easy Training**: One command to train from scratch
- **AWS Integration**: Download models from S3

## Common Tasks

### Train a new model
```bash
python scripts/train_model.py
```

### Run the frontend
```bash
streamlit run frontend/app.py
```

### Download model from S3
```bash
python scripts/s3_utils.py
```

## Architecture

**Backend** (`backend/`)
- `model/classifier.py`: Main ML model class
- `services/prediction_service.py`: Business logic
- `utils/preprocessing.py`: Text preprocessing

**Frontend** (`frontend/`)
- `app.py`: Streamlit application

**Shared** (`shared/`)
- `config.py`: Configuration
- `constants.py`: Constants

## Need Help?

See the main [README.md](README.md) for detailed documentation.
