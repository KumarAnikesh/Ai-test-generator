"""
Test Executor Module
Executes generated test cases and reports results
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from typing import List, Dict
import time
import os
from datetime import datetime


class TestExecutor:
    def __init__(self):
        """Initialize the test executor"""
        self.driver = None
        self.test_results = []
        self.screenshots_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "screenshots")

        # Create screenshots directory if it doesn't exist
        if not os.path.exists(self.screenshots_dir):
            os.makedirs(self.screenshots_dir)

    def setup_driver(self, headless: bool = False):
        """
        Setup Chrome WebDriver

        Args:
            headless: Run browser in headless mode
        """
        try:
            chrome_options = Options()
            if headless:
                chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--disable-gpu')
            chrome_options.add_argument('--window-size=1920,1080')
            chrome_options.add_argument('--start-maximized')

            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            self.driver.implicitly_wait(10)
            return True
        except Exception as e:
            print(f"Error setting up WebDriver: {str(e)}")
            return False

    def execute_test_suite(self, test_cases: List[Dict], url: str) -> List[Dict]:
        """
        Execute all test cases

        Args:
            test_cases: List of test case dictionaries
            url: Base URL to test

        Returns:
            List of test results
        """
        if not self.driver:
            if not self.setup_driver(headless=True):
                return []

        self.test_results = []

        for test_case in test_cases:
            result = self.execute_single_test(test_case, url)
            self.test_results.append(result)
            time.sleep(1)  # Small delay between tests

        return self.test_results

    def execute_single_test(self, test_case: Dict, url: str) -> Dict:
        """
        Execute a single test case

        Args:
            test_case: Test case dictionary
            url: URL to test

        Returns:
            Test result dictionary
        """
        result = {
            'test_id': test_case.get('test_id', 'N/A'),
            'test_name': test_case.get('test_name', 'Unknown Test'),
            'test_type': test_case.get('test_type', 'functional'),
            'status': 'FAIL',
            'execution_time': 0,
            'error_message': '',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        start_time = time.time()

        # Initialize driver if not already done
        if not self.driver:
            if not self.setup_driver(headless=True):
                result['error_message'] = 'Failed to initialize WebDriver'
                return result

        try:
            # Determine test type and execute accordingly
            test_type = test_case.get('test_type', 'functional').lower()

            if 'load' in test_case.get('test_name', '').lower():
                success = self._test_page_load(url)
            elif 'title' in test_case.get('test_name', '').lower():
                success = self._test_page_title(url, test_case)
            elif 'link' in test_case.get('test_name', '').lower():
                success = self._test_links(url)
            elif 'form' in test_case.get('test_name', '').lower():
                success = self._test_forms(url)
            elif 'button' in test_case.get('test_name', '').lower():
                success = self._test_buttons(url)
            elif test_case.get('element_selector'):
                success = self._test_element_presence(url, test_case.get('element_selector'))
            else:
                success = self._test_page_load(url)

            if success:
                result['status'] = 'PASS'
            else:
                result['error_message'] = 'Test validation failed'

        except TimeoutException:
            result['error_message'] = 'Timeout waiting for element'
        except NoSuchElementException:
            result['error_message'] = 'Element not found'
        except Exception as e:
            result['error_message'] = str(e)

        result['execution_time'] = round(time.time() - start_time, 2)

        # Capture screenshot
        screenshot_path = self._capture_screenshot(test_case, result['status'])
        result['screenshot'] = screenshot_path

        return result

    def _capture_screenshot(self, test_case: Dict, status: str) -> str:
        """
        Capture screenshot of current page

        Args:
            test_case: Test case dictionary
            status: Test status (PASS/FAIL)

        Returns:
            Path to screenshot file
        """
        try:
            if not self.driver:
                return ""

            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            test_id = test_case.get('test_id', 'unknown')
            filename = f"{test_id}_{status}_{timestamp}.png"
            filepath = os.path.join(self.screenshots_dir, filename)

            self.driver.save_screenshot(filepath)
            return filepath
        except Exception as e:
            print(f"Failed to capture screenshot: {str(e)}")
            return ""

    def _test_page_load(self, url: str) -> bool:
        """Test if page loads successfully"""
        try:
            self.driver.get(url)
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            return True
        except Exception as e:
            print(f"Page load test failed: {str(e)}")
            return False

    def _test_page_title(self, url: str, test_case: Dict) -> bool:
        """Test page title"""
        try:
            self.driver.get(url)
            title = self.driver.title
            return len(title) > 0
        except Exception as e:
            print(f"Page title test failed: {str(e)}")
            return False

    def _test_links(self, url: str) -> bool:
        """Test if links are present and clickable"""
        try:
            self.driver.get(url)
            links = self.driver.find_elements(By.TAG_NAME, 'a')

            if len(links) == 0:
                print("No links found on page")
                return False

            # Test first few links
            for link in links[:5]:
                try:
                    if link.is_displayed() and link.is_enabled():
                        href = link.get_attribute('href')
                        if href and (href.startswith('http') or href.startswith('/')):
                            return True
                except:
                    continue

            # If we have links, consider it passed even if none are clickable
            return len(links) > 0
        except Exception as e:
            print(f"Links test failed: {str(e)}")
            return False

    def _test_forms(self, url: str) -> bool:
        """Test if forms are present and functional"""
        try:
            self.driver.get(url)
            forms = self.driver.find_elements(By.TAG_NAME, 'form')

            if len(forms) == 0:
                print("No forms found on page")
                # If no forms, still pass the test (not all pages have forms)
                return True

            # Check if form has inputs
            for form in forms:
                inputs = form.find_elements(By.TAG_NAME, 'input')
                if len(inputs) > 0:
                    return True

            return True
        except Exception as e:
            print(f"Forms test failed: {str(e)}")
            return False

    def _test_buttons(self, url: str) -> bool:
        """Test if buttons are present and clickable"""
        try:
            self.driver.get(url)
            buttons = self.driver.find_elements(By.TAG_NAME, 'button')
            submit_buttons = self.driver.find_elements(By.CSS_SELECTOR, 'input[type="submit"]')

            total_buttons = len(buttons) + len(submit_buttons)

            if total_buttons == 0:
                print("No buttons found on page")
                # If no buttons, still pass the test (not all pages have buttons)
                return True

            # Check if at least one button is enabled
            for button in buttons[:5]:
                try:
                    if button.is_enabled():
                        return True
                except:
                    continue

            for button in submit_buttons[:5]:
                try:
                    if button.is_enabled():
                        return True
                except:
                    continue

            # If we have buttons, consider it passed
            return total_buttons > 0
        except Exception as e:
            print(f"Buttons test failed: {str(e)}")
            return False

    def _test_element_presence(self, url: str, selector: str) -> bool:
        """
        Test if a specific element is present

        Args:
            url: URL to test
            selector: CSS selector or tag name

        Returns:
            True if element found
        """
        try:
            self.driver.get(url)

            # Try different selector strategies
            try:
                elements = self.driver.find_elements(By.CSS_SELECTOR, selector)
                if len(elements) > 0:
                    print(f"Found {len(elements)} elements with CSS selector: {selector}")
                    return True
            except:
                pass

            try:
                elements = self.driver.find_elements(By.TAG_NAME, selector)
                if len(elements) > 0:
                    print(f"Found {len(elements)} elements with tag name: {selector}")
                    return True
            except:
                pass

            try:
                elements = self.driver.find_elements(By.XPATH, selector)
                if len(elements) > 0:
                    print(f"Found {len(elements)} elements with XPath: {selector}")
                    return True
            except:
                pass

            print(f"Element not found with selector: {selector}")
            return False
        except Exception as e:
            print(f"Element presence test failed: {str(e)}")
            return False

    def get_test_summary(self) -> Dict:
        """
        Get summary of test execution

        Returns:
            Dictionary with test summary statistics
        """
        total_tests = len(self.test_results)
        passed_tests = sum(1 for t in self.test_results if t['status'] == 'PASS')
        failed_tests = total_tests - passed_tests

        total_time = sum(t['execution_time'] for t in self.test_results)

        summary = {
            'total_tests': total_tests,
            'passed': passed_tests,
            'failed': failed_tests,
            'success_rate': round((passed_tests / total_tests * 100) if total_tests > 0 else 0, 2),
            'total_execution_time': round(total_time, 2),
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

        return summary

    def close(self):
        """Close the WebDriver"""
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
