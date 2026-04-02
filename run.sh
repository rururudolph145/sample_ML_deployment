#!/bin/bash
# Run script for the disaster tweet classification app

set -e

# Activate virtual environment
source .venv/bin/activate

# Start FastAPI backend in background
echo "Starting FastAPI backend on port 8000..."
uvicorn backend.app:app --host 127.0.0.1 --port 8000 &
API_PID=$!

# Wait for API to be ready
sleep 3

# Start Streamlit frontend in background
echo "Starting Streamlit frontend on port 8501..."
streamlit run frontend/app_api.py --server.address=127.0.0.1 --server.port=8501 &
STREAMLIT_PID=$!

echo ""
echo "Services started:"
echo "  - FastAPI:   PID $API_PID (http://127.0.0.1:8000)"
echo "  - Streamlit: PID $STREAMLIT_PID (http://127.0.0.1:8501)"
echo ""
echo "To stop services: kill $API_PID $STREAMLIT_PID"

# Trap to cleanup on exit
cleanup() {
    echo "Stopping services..."
    kill $API_PID 2>/dev/null || true
    kill $STREAMLIT_PID 2>/dev/null || true
}
trap cleanup EXIT

# Wait for both processes
wait
