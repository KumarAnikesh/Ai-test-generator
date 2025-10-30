# ai-test-generator

## Overview
The AI Test Generator is a Python application that leverages a local Ollama model to generate automated test cases based on web content. It features a user-friendly interface built with Tkinter, allowing users to easily interact with the AI engine and generate test scenarios.

## Features
- Connects to a local Ollama server for AI-based test case generation.
- Scrapes HTML content from specified URLs and simplifies it for analysis.
- Generates comprehensive test cases, including functional, edge, and negative scenarios.
- User interface built with Tkinter for easy interaction.

## Project Structure
```
ai-test-generator
├── src
│   ├── models
│   ├── ui
│   ├── utils
│   └── main.py
├── tests
├── requirements.txt
├── setup.py
└── README.md
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd ai-test-generator
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
1. Ensure that the local Ollama server is running.
2. Run the application:
   ```
   python src/main.py
   ```

3. Use the Tkinter interface to input URLs and generate test cases.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.