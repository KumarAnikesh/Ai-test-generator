#!/bin/bash

echo "================================"
echo "AI Test Generator - Installation"
echo "================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 is not installed!"
    echo "Please install Python 3.8 or higher from https://python.org"
    exit 1
fi

echo "✓ Python found:"
python3 --version
echo ""

# Check pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ Error: pip3 is not installed!"
    exit 1
fi

echo "✓ pip3 found"
echo ""

# Check Chrome
if command -v google-chrome &> /dev/null || command -v chromium &> /dev/null || [ -d "/Applications/Google Chrome.app" ]; then
    echo "✓ Chrome browser found"
else
    echo "⚠️  Warning: Chrome browser not detected"
    echo "Please install Chrome from https://www.google.com/chrome/"
fi
echo ""

# Check Ollama
echo "Checking for Ollama..."
if command -v ollama &> /dev/null; then
    echo "✓ Ollama is installed"
    
    # Check if Ollama is running
    if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
        echo "✓ Ollama is running"
        
        # List available models
        echo ""
        echo "Available Ollama models:"
        ollama list
    else
        echo "⚠️  Ollama is installed but not running"
        echo "Start it with: ollama serve"
    fi
else
    echo "❌ Ollama is not installed"
    echo ""
    echo "Install Ollama:"
    echo "  macOS/Linux: curl https://ollama.ai/install.sh | sh"
    echo "  Windows: Download from https://ollama.ai"
    echo ""
    echo "After installation:"
    echo "  1. ollama serve"
    echo "  2. ollama pull llama2"
    echo ""
    read -p "Continue without Ollama? (y/n) " -n 1 -r
    echo ""
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi
echo ""

# Install Python dependencies
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo ""
    echo "✓ Installation complete!"
    echo ""
    echo "Next steps:"
    echo "  1. Ensure Ollama is running: ollama serve"
    echo "  2. Pull a model: ollama pull llama2"
    echo "  3. Run the app: ./run.sh"
    echo ""
else
    echo ""
    echo "❌ Installation failed!"
    echo "Please check the errors above"
    exit 1
fi
