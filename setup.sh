#!/usr/bin/env bash
# Quick setup script for Linux / macOS
set -e

echo "🔧  Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "📦  Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "✅  Done!  Next steps:"
echo "   1. Activate the venv   →  source venv/bin/activate"
echo "   2. Start Ollama        →  ollama serve"
echo "   3. Pull the model      →  ollama pull llama3.2"
echo "   4. Run the app         →  streamlit run app.py"
