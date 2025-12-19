#!/bin/bash
# Setup script for sentiment classification app

set -e

echo "🚀 Setting up sentiment classification environment..."

# Check if Python 3.12 is available
if ! command -v python3.12 &> /dev/null; then
    echo "❌ Python 3.12 not found. Please install Python 3.12 first."
    exit 1
fi

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "📦 Installing uv..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
fi

# Set Python version
echo "🐍 Setting Python version to 3.12.1..."
pyenv local 3.12.1 || echo "⚠️  pyenv not found or version not available"

# Create virtual environment
if [ ! -d ".venv" ]; then
    echo "📁 Creating virtual environment..."
    uv venv .venv
else
    echo "✓ Virtual environment already exists"
fi

# Install dependencies
echo "📦 Installing dependencies..."
uv pip install -r requirements.txt --python .venv/bin/python

echo "✅ Setup complete!"
echo ""
echo "To activate the environment, run:"
echo "  source .venv/bin/activate"
echo ""
echo "To run the app:"
echo "  streamlit run app.py"
