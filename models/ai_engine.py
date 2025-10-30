# models/ai_engine.py

import json
import time
from openai import OpenAI
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import requests
from typing import Dict, List, Any

# Constants for test configuration
DEFAULT_TIMEOUT = 10
BASE_URL = "https://gemini.google.com/app"  # Update this based on your target URL

class AITestEngine:
    def __init__(self):
        """Initializes the client to connect to the local Ollama server."""
        try:
            self.client = OpenAI(
                base_url="http://localhost:11434/v1",
                api_key="ollama"  # Required by the library but not used by Ollama
            )
            # A quick check to see if the server is responsive
            self.client.models.list() 
            print("✅ Ollama AI Engine initialized successfully.")
        except Exception as e:
            print("🚨 Error: Could not connect to local Ollama server.")
            print("Please ensure Ollama is running in a separate terminal with 'ollama run llama3:8b'")
            raise

        self.model = "ollama/mistral"
        self.api_url = "http://localhost:11434/api/generate"

    def scrape_and_simplify_html(self, url: str) -> str:
        # (This function is unchanged)
        try:
            print(f"Scraping URL: {url}")
            options = webdriver.ChromeOptions()
            options.add_argument("--headless")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            options.add_argument("--window-size=1920,1080")
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            driver.get(url)
            time.sleep(2)
            soup = BeautifulSoup(driver.page_source, "lxml")
            driver.quit()
            tags = soup.find_all(['button', 'input', 'a', 'textarea', 'select'])
            simplified_html = ""
            for tag in tags:
                attrs = {key: value for key, value in tag.attrs.items() if key in ['id', 'name', 'class', 'type', 'placeholder', 'href', 'aria-label', 'role', 'title']}
                tag_name = tag.name
                tag_text = tag.get_text(strip=True)
                simplified_html += f"<{tag_name} "
                simplified_html += " ".join([f'{key}="{value}"' for key, value in attrs.items()])
                simplified_html += f">{tag_text}</{tag_name}>\n"
            print("Scraping and simplification complete.")
            return simplified_html
        except Exception as e:
            print(f"Error during scraping: {e}")
            return f"Error: Could not scrape the URL. {e}"

    def generate_all_tests_from_url(self, url: str) -> dict:
        simplified_html = self.scrape_and_simplify_html(url)
        if simplified_html.startswith("Error"):
            return {"error": simplified_html}

        prompt = f"""
        As an expert QA automation engineer, your task is to create a full test suite for the webpage at the following URL: {url}
        I have scraped a simplified version of the page's HTML, focusing only on interactive elements. Analyze this HTML structure to understand the page's functionality.
        **Simplified HTML:**
        ```html
        {simplified_html}
        ```
        **Your Tasks:**
        1. Infer Functionality: Based on the HTML, determine the primary purpose of this page.
        2. Identify Locators: Identify the best locators for the key interactive elements.
        3. Generate Test Cases: Create a comprehensive set of test scenarios.
        4. Write Code: For each scenario, write a complete, runnable Python test script using `pytest` and `selenium`.
        **Output Format:**
        Provide your response as a single, valid JSON object with keys: "functional_tests", "edge_cases", and "negative_tests".
        Each key must be a list of test case objects. Each object must have keys: "scenario", "steps", "expected_result", and "selenium_code".
        """
        
        try:
            print("Sending request to local Ollama model...")
            response = self.client.chat.completions.create(
                model="llama3:8b", # Or whichever model you are running with Ollama
                messages=[{"role": "user", "content": prompt}],
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"Error during local model generation: {e}")
            return {"error": f"An error occurred with the local Ollama model: {str(e)}"}

    def analyze_requirements(self, requirements: str) -> Dict[str, List[Dict[str, Any]]]:
        """
        Analyzes requirements and generates test scenarios using the Ollama API.
        """
        prompt = f"""
        Generate test scenarios for the following requirements:
        {requirements}
        
        Return ONLY a valid JSON object with this EXACT format:
        {{
            "positive_scenarios": [
                {{
                    "id": "unique_id",
                    "description": "scenario description",
                    "steps": ["step 1", "step 2", "..."],
                    "expected_result": "expected outcome",
                    "selenium_code": "complete selenium test code"
                }}
            ],
            "negative_scenarios": [
                {{
                    "id": "unique_id",
                    "description": "scenario description",
                    "steps": ["step 1", "step 2", "..."],
                    "expected_result": "expected outcome",
                    "selenium_code": "complete selenium test code"
                }}
            ]
        }}
        """
        
        try:
            # Make direct API call to Ollama
            response = requests.post(
                self.api_url,
                json={
                    "model": "llama3:8b",
                    "prompt": prompt,
                    "stream": False
                }
            )
            response.raise_for_status()
            
            # Parse the response
            response_json = response.json()
            if not response_json or 'response' not in response_json:
                print("No valid response from Ollama API")
                return self._get_default_scenarios()
            
            # Try to parse the AI response as JSON
            try:
                result = json.loads(response_json['response'])
                if isinstance(result, dict) and 'positive_scenarios' in result and 'negative_scenarios' in result:
                    return result
            except json.JSONDecodeError as e:
                print(f"Failed to parse AI response as JSON: {e}")
            
            return self._get_default_scenarios()
                
        except Exception as e:
            print(f"AI Engine Error: {str(e)}")
            return self._get_default_scenarios()
    
    def _get_default_scenarios(self) -> Dict[str, List[Dict[str, Any]]]:
        """Returns default test scenarios with actual Selenium code"""
        return {
            "positive_scenarios": [
                {
                    "id": "LOGIN_001",
                    "description": "Successful login with valid credentials",
                    "steps": [
                        "Enter valid username",
                        "Enter valid password",
                        "Click login button"
                    ],
                    "expected_result": "User should be logged in successfully",
                    "selenium_code": """
def test_successful_login(driver):
    \"\"\"Test successful login with valid credentials\"\"\"
    # Navigate to the website
    driver.get(URL)
    
    try:
        # Enter username
        username_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="text"]'))
        )
        username_field.send_keys("valid_user")
        
        # Enter password
        password_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="password"]'))
        )
        password_field.send_keys("valid_password")
        
        # Click login button
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[type="submit"]'))
        )
        login_button.click()
        
        # Verify successful login
        success_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '.success-message'))
        )
        assert success_message.is_displayed()
        
    except Exception as e:
        raise AssertionError(f"Login test failed: {str(e)}")
"""
                }
            ],
            "negative_scenarios": [
                {
                    "id": "LOGIN_002",
                    "description": "Login attempt with invalid credentials",
                    "steps": [
                        "Enter invalid username",
                        "Enter invalid password",
                        "Click login button"
                    ],
                    "expected_result": "Error message should be displayed",
                    "selenium_code": """
def test_invalid_login(driver):
    \"\"\"Test login failure with invalid credentials\"\"\"
    # Navigate to the website
    driver.get(URL)
    
    try:
        # Enter invalid username
        username_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="text"]'))
        )
        username_field.send_keys("invalid_user")
        
        # Enter invalid password
        password_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="password"]'))
        )
        password_field.send_keys("invalid_password")
        
        # Click login button
        login_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[type="submit"]'))
        )
        login_button.click()
        
        # Verify error message
        error_message = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, '.error-message'))
        )
        assert error_message.is_displayed()
        
    except Exception as e:
        raise AssertionError(f"Invalid login test failed: {str(e)}")
"""
                }
            ]
        }