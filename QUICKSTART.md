# Quick Start Guide

Get started with AI-Based Automated Test Generator in 5 minutes!

## Prerequisites

1. **Install Ollama**
   ```bash
   # macOS/Linux
   curl https://ollama.ai/install.sh | sh

   # Or download from: https://ollama.ai
   ```

2. **Pull an AI model**
   ```bash
   ollama pull llama2
   ```

3. **Start Ollama**
   ```bash
   ollama serve
   ```

## Installation

1. **Install Python dependencies**
   ```bash
   cd ai-test-generator
   pip install -r requirements.txt
   ```

## Running the Application

### Option 1: Using the run script (macOS/Linux)
```bash
./run.sh
```

### Option 2: Manual start
```bash
cd src
python3 main.py
```

## Using the Application

### Step 1: Enter Website URL
- Type or paste the website URL you want to test
- Example: `https://example.com`

### Step 2: Select AI Model
- Choose from: llama2, llama3, mistral, codellama
- Recommended: llama2 (faster)

### Step 3: Generate Test Cases
- Click "1. Generate Test Cases"
- Wait for AI to analyze and generate tests (30-60 seconds)
- View generated test cases in the output window

### Step 4: Execute Tests
- Click "2. Execute Tests"
- Watch tests run automatically
- See pass/fail results in real-time

### Step 5: Generate Reports
- Click "3. Generate PDF Reports"
- Reports will be saved in the `reports/` folder
- Click "Yes" to open the reports folder

## Example Test Run

1. URL: `https://www.python.org`
2. Model: `llama2`
3. Click "Generate Test Cases" ’ Wait for 10 test cases
4. Click "Execute Tests" ’ See 8 PASS, 2 FAIL
5. Click "Generate PDF Reports" ’ View professional reports

## Troubleshooting

### "Ollama not available" error
```bash
# Make sure Ollama is running
ollama serve

# In another terminal, verify:
ollama list
```

### GUI doesn't appear
```bash
# Install tkinter (Linux only)
sudo apt-get install python3-tk
```

### Module not found errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

## Tips for Best Results

1. **Use simple websites first**: Start with simpler websites to test the tool
2. **Check Ollama**: Ensure Ollama is running before starting
3. **Internet required**: You need internet for website access and ChromeDriver
4. **Be patient**: AI generation can take 30-60 seconds
5. **View logs**: Watch the output window for detailed progress

## What to Expect

### Generated Test Cases
- **5-10 test cases** per website
- Tests for page load, forms, buttons, links
- Prioritized by importance (high/medium/low)
- Detailed steps and expected results

### Test Execution
- **Automated browser testing** using Selenium
- Tests run in headless mode (no visible browser)
- Real-time status updates
- Execution time per test

### PDF Reports
- **Professional formatting** with tables and colors
- Test Cases Report: All generated tests
- Test Results Report: Pass/fail status with details
- Timestamped for tracking

## Common Use Cases

1. **Quick website validation**: Test if a website is functional
2. **Regression testing**: Re-run tests after changes
3. **Documentation**: Generate test case documentation
4. **QA reports**: Create professional test reports for clients

## Next Steps

- Read the full [README.md](README.md) for detailed information
- Experiment with different AI models
- Test various websites
- Review generated PDF reports

---

**Need Help?** Check the Troubleshooting section in README.md
