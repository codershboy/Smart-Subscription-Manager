#!/bin/bash
cd "$(dirname "$0")"

# Activate the virtual environment
source venv/bin/activate

# Add current directory to PYTHONPATH
export PYTHONPATH=$(pwd)

# Run the app
python main.py
