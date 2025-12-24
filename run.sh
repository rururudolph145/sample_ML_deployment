#!/bin/bash
# Quick run script for the disaster tweet classification app

# Activate virtual environment
source .venv/bin/activate

# Start FastAPI backend in background
echo "Starting FastAPI backend on port 8000..."
(cd backend && python app.py) &
API_PID=$!

# Wait for API to be ready
sleep 3

# Start Streamlit frontend
echo "Starting Streamlit frontend on port 8501..."
streamlit run frontend/app_api.py --server.address=0.0.0.0 --server.port=8501

# Cleanup: kill API when Streamlit exits
kill $API_PID 2>/dev/null

