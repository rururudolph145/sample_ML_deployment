# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Disaster Tweet Classification app using TinyBERT model with a monorepo structure. Two frontend options: direct model inference (Streamlit) or API-based (FastAPI + Streamlit).

## Commands

### Run Application
```bash
./run.sh                           # Start FastAPI (8000) + Streamlit (8501) together
cd backend && python app.py        # Backend API only (port 8000)
streamlit run frontend/app.py      # Direct inference frontend (port 8501)
streamlit run frontend/app_api.py  # API-based frontend (port 8501)
```

### Model Training & Download
```bash
./train.sh                    # Train model (~2-3 min on CPU), uploads to S3
python scripts/train_model.py # Same as above
./download_model.sh           # Download model from S3
python scripts/s3_utils.py    # Same as above
```

### Testing
```bash
pytest                        # Run all tests
pytest path/to/test.py        # Run single test file
pytest -v                     # Verbose output
```

### Environment Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Architecture

```
Request → Streamlit UI → PredictionService → DisasterTweetClassifier → TinyBERT Model
              │                                        │
              └──(API mode)──→ FastAPI ───────────────┘
```

**Key Classes:**
- `DisasterTweetClassifier` (backend/model/classifier.py) - Loads model, handles inference, auto-downloads from S3 if missing
- `PredictionService` (backend/services/prediction_service.py) - Wraps classifier with preprocessing
- `NLPDataInput/NLPDataOutput` (scripts/data_model.py) - Pydantic schemas for API validation

**API Endpoint:**
```
POST /api/v1/disaster_tweet_classification
Body: {"text": ["tweet1", "tweet2"], "user_id": "user@email.com"}
Returns: {"text": [...], "label": [...], "confidence": [...], "prediction_time": ms}
```

## Configuration

All config in `shared/config.py`:
- Model: `huawei-noah/TinyBert_General_4L_312D`
- Model path: `models/tinybert_disaster_tweet/`
- Labels: `disaster` (1), `general` (0)

AWS settings (env vars or defaults):
- `AWS_BUCKET_NAME` (default: test-jason-20251222)
- `AWS_DEFAULT_REGION` (default: ap-northeast-1)
- `S3_MODEL_PREFIX` (default: ml-models/tinybert_disaster_tweet)

## S3 Model Storage

Uses manifest-based download (no ListBucket permission required):
1. Upload creates `files.txt` manifest listing all model files
2. Download reads manifest, fetches each file individually
3. Function: `download_s3_folder()` in scripts/s3_utils.py

## Development Workflow
This project proceeds with following workflow:
- Requirement definition
- Task breakdown
- Implementation and testing
- Code quality check


### 1. Requirement Definition
Given a certain feature to be added, put into feature/ folder this following scenario using Gherkin format:
```
Feature: Feature name
  Feature explanation

  Scenario: Scenario Name
    Given [given_scenario]
    When [action]
    Then [expected result]
    And [additional expected result]
```

### 2. Task Breakdown
From the gherkin scenario, extract tasks into task.md:
- Clarificaiton of required features for implementation
- Decide priority of task
- In checkbox style, put progress as follows ([x]: finished, [-]: in_progress, [ ]: not finished)

### 3. Implementation and testing
implement task from tasks.md:
- Backend: Proceed back and forth using TDD(Test Driven Development) 
    - perform unit testing repeatedly
    - During implementation, use sub-agent: tdd-backend-developer

### 4. Code Quality Check
Before committing, perform checking to improve the quality of the code.

Static Analysis: Run linter to detect coding standard violations and potential bugs.

```bash
# Run static analysis on entire project
./lint.sh

# Or run individually:
ruff check . --fix    # Lint and auto-fix issues
ruff format .         # Format code (PEP 8)
```

Configuration is in `pyproject.toml` (ruff settings, ignored rules, excluded directories).

Test Coverage: Verify and improve how much of the code is covered by tests.

```bash
# Run tests with coverage report
pytest --cov=backend --cov=scripts --cov=shared --cov-report=html

# Coverage report generated in htmlcov/
```
