"""
Ollama Integration Module
Handles AI-powered test case generation using local Ollama models
"""

import ollama
import json
from typing import List, Dict


class OllamaTestGenerator:
    def __init__(self, model_name: str = "llama2"):
        """
        Initialize the Ollama Test Generator

        Args:
            model_name: Name of the Ollama model to use (default: llama2)
        """
        self.model_name = model_name

    def check_ollama_available(self) -> bool:
        """Check if Ollama is running and accessible"""
        try:
            ollama.list()
            return True
        except Exception as e:
            print(f"Ollama not available: {str(e)}")
            return False

    def generate_test_cases(self, website_url: str, page_structure: Dict) -> List[Dict]:
        """
        Generate test cases using AI based on website structure

        Args:
            website_url: URL of the website to test
            page_structure: Dictionary containing page elements and structure

        Returns:
            List of test case dictionaries
        """

        # Prepare the prompt for AI
        prompt = self._create_test_generation_prompt(website_url, page_structure)

        try:
            # Call Ollama API
            response = ollama.chat(
                model=self.model_name,
                messages=[
                    {
                        'role': 'system',
                        'content': 'You are an expert software testing engineer. Generate comprehensive test cases in JSON format.'
                    },
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ]
            )

            # Parse the response
            test_cases = self._parse_ai_response(response['message']['content'])
            return test_cases

        except Exception as e:
            print(f"Error generating test cases: {str(e)}")
            return self._generate_fallback_tests(website_url, page_structure)

    def _create_test_generation_prompt(self, url: str, structure: Dict) -> str:
        """Create a detailed prompt for test case generation"""

        prompt = f"""
Generate comprehensive test cases for the website: {url}

Website Structure Analysis:
- Total Links: {structure.get('links_count', 0)}
- Total Forms: {structure.get('forms_count', 0)}
- Total Buttons: {structure.get('buttons_count', 0)}
- Total Input Fields: {structure.get('inputs_count', 0)}
- Page Title: {structure.get('title', 'N/A')}

Elements Found:
{json.dumps(structure.get('elements', {}), indent=2)}

Please generate test cases covering:
1. Navigation testing (links and menus)
2. Form validation (if forms exist)
3. Button functionality
4. Page load and performance
5. Responsive design elements
6. Accessibility checks

Return ONLY a valid JSON array with this exact structure:
[
  {{
    "test_id": "TC001",
    "test_name": "Test Name",
    "test_type": "functional/ui/performance",
    "description": "What this test does",
    "steps": ["Step 1", "Step 2"],
    "expected_result": "Expected outcome",
    "priority": "high/medium/low",
    "element_selector": "CSS selector or XPath if applicable"
  }}
]

Generate at least 5-10 relevant test cases. Return ONLY the JSON array, no additional text.
"""
        return prompt

    def _parse_ai_response(self, response: str) -> List[Dict]:
        """Parse AI response and extract test cases"""
        try:
            # Try to find JSON array in the response
            start_idx = response.find('[')
            end_idx = response.rfind(']') + 1

            if start_idx != -1 and end_idx != 0:
                json_str = response[start_idx:end_idx]
                test_cases = json.loads(json_str)

                # Validate structure
                if isinstance(test_cases, list) and len(test_cases) > 0:
                    return test_cases

            # If parsing fails, return fallback
            return []

        except json.JSONDecodeError as e:
            print(f"JSON parsing error: {str(e)}")
            return []

    def _generate_fallback_tests(self, url: str, structure: Dict) -> List[Dict]:
        """Generate basic fallback test cases if AI fails"""
        fallback_tests = [
            {
                "test_id": "TC001",
                "test_name": "Page Load Test",
                "test_type": "functional",
                "description": "Verify that the webpage loads successfully",
                "steps": [
                    f"Navigate to {url}",
                    "Wait for page to load",
                    "Verify page title is present"
                ],
                "expected_result": "Page loads without errors and title is visible",
                "priority": "high",
                "element_selector": "body"
            },
            {
                "test_id": "TC002",
                "test_name": "Title Verification",
                "test_type": "functional",
                "description": "Verify page title matches expected value",
                "steps": [
                    f"Navigate to {url}",
                    "Get page title",
                    "Compare with expected title"
                ],
                "expected_result": f"Page title is: {structure.get('title', 'N/A')}",
                "priority": "medium",
                "element_selector": "title"
            }
        ]

        # Add tests for links if present
        if structure.get('links_count', 0) > 0:
            fallback_tests.append({
                "test_id": "TC003",
                "test_name": "Navigation Links Test",
                "test_type": "functional",
                "description": "Verify all navigation links are clickable",
                "steps": [
                    f"Navigate to {url}",
                    "Find all links on the page",
                    "Verify links are clickable and not broken"
                ],
                "expected_result": "All links are functional",
                "priority": "high",
                "element_selector": "a"
            })

        # Add tests for forms if present
        if structure.get('forms_count', 0) > 0:
            fallback_tests.append({
                "test_id": "TC004",
                "test_name": "Form Validation Test",
                "test_type": "functional",
                "description": "Verify form fields and submission",
                "steps": [
                    f"Navigate to {url}",
                    "Locate form elements",
                    "Test form validation",
                    "Submit form with valid data"
                ],
                "expected_result": "Form validates correctly and submits successfully",
                "priority": "high",
                "element_selector": "form"
            })

        # Add button test if buttons present
        if structure.get('buttons_count', 0) > 0:
            fallback_tests.append({
                "test_id": "TC005",
                "test_name": "Button Functionality Test",
                "test_type": "functional",
                "description": "Verify all buttons are clickable and functional",
                "steps": [
                    f"Navigate to {url}",
                    "Find all buttons",
                    "Verify buttons are enabled and clickable"
                ],
                "expected_result": "All buttons function as expected",
                "priority": "medium",
                "element_selector": "button"
            })

        return fallback_tests

    def generate_test_report_summary(self, test_results: List[Dict]) -> str:
        """
        Generate a summary report using AI

        Args:
            test_results: List of test results with pass/fail status

        Returns:
            AI-generated summary text
        """
        try:
            total_tests = len(test_results)
            passed_tests = sum(1 for t in test_results if t.get('status') == 'PASS')
            failed_tests = total_tests - passed_tests

            prompt = f"""
Generate a concise executive summary for the following test execution results:

Total Tests: {total_tests}
Passed: {passed_tests}
Failed: {failed_tests}
Success Rate: {(passed_tests/total_tests*100):.2f}%

Test Details:
{json.dumps(test_results, indent=2)}

Provide a brief summary (3-4 sentences) highlighting:
1. Overall test execution status
2. Key findings or issues
3. Recommendations if tests failed

Keep it professional and concise.
"""

            response = ollama.chat(
                model=self.model_name,
                messages=[
                    {
                        'role': 'system',
                        'content': 'You are a QA test report analyst. Provide concise, professional summaries.'
                    },
                    {
                        'role': 'user',
                        'content': prompt
                    }
                ]
            )

            return response['message']['content']

        except Exception as e:
            return f"Test execution completed: {passed_tests}/{total_tests} tests passed."
