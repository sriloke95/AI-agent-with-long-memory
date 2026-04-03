#!/bin/bash
echo "Setting up AI Agent environment..."

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create necessary directories
mkdir -p data/embeddings data/conversations logs

# Copy env example
cp .env.example .env
echo "Setup complete! Add your OPENAI_API_KEY to .env file"
