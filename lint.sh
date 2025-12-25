#!/bin/bash
# Lint and format Python code

source .venv/bin/activate

echo "Running ruff linter..."
ruff check . --fix

echo ""
echo "Running ruff formatter..."
ruff format .

echo ""
echo "Lint complete!"
