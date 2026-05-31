#!/bin/bash
set -e

cd "$(dirname "$0")"

if [ ! -d ".venv" ]; then
  echo "Creating virtual environment..."
  python3.13 -m venv .venv
fi

if ! .venv/bin/python -c "import fastapi" 2>/dev/null; then
  echo "Installing dependencies..."
  .venv/bin/pip install -r requirements.txt --quiet
fi

echo "Starting AskMyDocs backend at http://localhost:8000"
.venv/bin/uvicorn main:app --reload --port 8000
