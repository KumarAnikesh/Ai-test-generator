#!/bin/bash

# AI Test Generator Run Script

echo "================================"
echo "AI-Based Automated Test Generator"
echo "================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed!"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

# Check if Ollama is running
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "Warning: Ollama does not appear to be running!"
    echo "Please start Ollama with: ollama serve"
    echo ""
    read -p "Do you want to continue anyway? (y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Check if requirements are installed
echo "Checking dependencies..."
if ! python3 -c "import selenium" 2>/dev/null; then
    echo "Installing required packages..."
    pip3 install -r requirements.txt
fi

echo ""
echo "Starting AI Test Generator..."
echo ""

# Run the application
cd src
python3 main.py
