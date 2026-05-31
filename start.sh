#!/bin/bash
set -e

VENV_DIR=".venv"

if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment..."
  python3 -m venv "$VENV_DIR"
fi

if ! "$VENV_DIR/bin/python" -c "import streamlit" 2>/dev/null; then
  echo "Installing dependencies..."
  "$VENV_DIR/bin/pip" install -r requirements.txt --quiet
fi

echo "Starting app at http://localhost:8501"
"$VENV_DIR/bin/streamlit" run app.py
