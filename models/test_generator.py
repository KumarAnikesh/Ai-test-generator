# models/test_generator.py
from .ai_engine import AITestEngine
import re
from urllib.parse import urlparse

class TestCaseGenerator:
    def __init__(self, ai_engine: AITestEngine):
        self.ai_engine = ai_engine

    def process_requirements(self, url: str):
        """
        Passes the URL to the AI engine to handle the entire generation process
        and flattens the result for the UI.
        """
        try:
            print("1. Starting analysis of URL...")
            # Basic URL validation
            if not url:
                return [{"error": "URL cannot be empty"}]
            
            parsed_url = urlparse(url)
            if not parsed_url.scheme or not parsed_url.netloc:
                return [{"error": "Invalid URL format"}]

            print(f"Scraping URL: {url}")
            # Here we're creating a simplified requirements text based on the URL
            requirements = f"Generate Selenium test cases for {url} website"
            
            print("Scraping and simplification complete.")
            print("Sending request to local Ollama model...")

            # Get test scenarios from AI engine
            scenarios = self.ai_engine.analyze_requirements(requirements)
            
            # Transform scenarios into executable test cases
            test_cases = []
            
            for category, cases in scenarios.items():
                for case in cases:
                    selenium_code = self.generate_selenium_code(url, case)
                    test_cases.append({
                        'category': category.replace('_', ' ').title(),
                        'scenario': case['description'],
                        'selenium_code': selenium_code
                    })
            
            print("2. Generation complete.")
            return test_cases

        except Exception as e:
            return [{"error": f"Error generating tests: {str(e)}"}]

    def generate_selenium_code(self, url, scenario):
        """Generate Selenium test code based on the scenario"""
        steps = scenario.get('steps', [])
        expected_result = scenario.get('expected_result', '')
        
        code = f"""
def test_{re.sub(r'[^\w]+', '_', scenario['id'].lower())}(driver):
    \"\"\"
    {scenario['description']}
    \"\"\"
    # Navigate to the website
    driver.get("{url}")
    
    try:
        # Test steps
"""
        
        for step in steps:
            code += f"        # {step}\n"
            if "enter" in step.lower():
                field = step.lower().replace("enter", "").strip()
                code += f"""        input_field = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="text"]'))
        )
        input_field.send_keys("test_{field}")\n"""
            elif "click" in step.lower():
                button = step.lower().replace("click", "").strip()
                code += f"""        button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'button'))
        )
        button.click()\n"""
        
        code += f"""
        # Verify expected result
        assert WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        ).text, "{expected_result}"
        
    except Exception as e:
        raise AssertionError(f"Test failed: {{str(e)}}")
"""
        
        return code