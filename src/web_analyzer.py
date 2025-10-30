"""
Web Analyzer Module
Analyzes website structure and extracts elements for test generation
"""

import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from typing import Dict, List
import time


class WebsiteAnalyzer:
    def __init__(self):
        """Initialize the website analyzer"""
        self.driver = None

    def setup_driver(self):
        """Setup Chrome WebDriver with options"""
        try:
            chrome_options = Options()
            chrome_options.add_argument('--headless')
            chrome_options.add_argument('--no-sandbox')
            chrome_options.add_argument('--disable-dev-shm-usage')
            chrome_options.add_argument('--disable-gpu')
            chrome_options.add_argument('--window-size=1920,1080')

            service = Service(ChromeDriverManager().install())
            self.driver = webdriver.Chrome(service=service, options=chrome_options)
            return True
        except Exception as e:
            print(f"Error setting up WebDriver: {str(e)}")
            return False

    def analyze_website(self, url: str) -> Dict:
        """
        Analyze a website and extract its structure

        Args:
            url: URL of the website to analyze

        Returns:
            Dictionary containing website structure information
        """
        if not self.driver:
            if not self.setup_driver():
                return self._get_basic_analysis(url)

        try:
            # Load the page
            self.driver.get(url)
            time.sleep(3)  # Wait for page to load

            # Wait for body to be present
            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )

            # Extract page information
            structure = {
                'url': url,
                'title': self.driver.title,
                'links_count': len(self.driver.find_elements(By.TAG_NAME, 'a')),
                'buttons_count': len(self.driver.find_elements(By.TAG_NAME, 'button')) +
                                len(self.driver.find_elements(By.CSS_SELECTOR, 'input[type="submit"]')),
                'inputs_count': len(self.driver.find_elements(By.TAG_NAME, 'input')),
                'forms_count': len(self.driver.find_elements(By.TAG_NAME, 'form')),
                'images_count': len(self.driver.find_elements(By.TAG_NAME, 'img')),
                'elements': {}
            }

            # Extract detailed element information
            structure['elements']['links'] = self._extract_links()
            structure['elements']['forms'] = self._extract_forms()
            structure['elements']['buttons'] = self._extract_buttons()
            structure['elements']['inputs'] = self._extract_inputs()

            return structure

        except Exception as e:
            print(f"Error analyzing website: {str(e)}")
            return self._get_basic_analysis(url)

    def _extract_links(self) -> List[Dict]:
        """Extract all links from the page"""
        links = []
        try:
            link_elements = self.driver.find_elements(By.TAG_NAME, 'a')[:10]  # Limit to 10
            for idx, link in enumerate(link_elements):
                try:
                    links.append({
                        'id': f'link_{idx}',
                        'text': link.text[:50] if link.text else 'No text',
                        'href': link.get_attribute('href') or 'No href',
                        'visible': link.is_displayed()
                    })
                except:
                    continue
        except Exception as e:
            print(f"Error extracting links: {str(e)}")
        return links

    def _extract_forms(self) -> List[Dict]:
        """Extract all forms from the page"""
        forms = []
        try:
            form_elements = self.driver.find_elements(By.TAG_NAME, 'form')
            for idx, form in enumerate(form_elements):
                try:
                    form_inputs = form.find_elements(By.TAG_NAME, 'input')
                    forms.append({
                        'id': f'form_{idx}',
                        'action': form.get_attribute('action') or 'No action',
                        'method': form.get_attribute('method') or 'GET',
                        'input_count': len(form_inputs)
                    })
                except:
                    continue
        except Exception as e:
            print(f"Error extracting forms: {str(e)}")
        return forms

    def _extract_buttons(self) -> List[Dict]:
        """Extract all buttons from the page"""
        buttons = []
        try:
            button_elements = self.driver.find_elements(By.TAG_NAME, 'button')[:10]
            submit_buttons = self.driver.find_elements(By.CSS_SELECTOR, 'input[type="submit"]')[:5]

            for idx, button in enumerate(button_elements):
                try:
                    buttons.append({
                        'id': f'button_{idx}',
                        'text': button.text[:50] if button.text else 'No text',
                        'type': button.get_attribute('type') or 'button',
                        'visible': button.is_displayed()
                    })
                except:
                    continue

            for idx, button in enumerate(submit_buttons):
                try:
                    buttons.append({
                        'id': f'submit_{idx}',
                        'value': button.get_attribute('value') or 'Submit',
                        'type': 'submit',
                        'visible': button.is_displayed()
                    })
                except:
                    continue
        except Exception as e:
            print(f"Error extracting buttons: {str(e)}")
        return buttons

    def _extract_inputs(self) -> List[Dict]:
        """Extract all input fields from the page"""
        inputs = []
        try:
            input_elements = self.driver.find_elements(By.TAG_NAME, 'input')[:15]
            for idx, input_elem in enumerate(input_elements):
                try:
                    inputs.append({
                        'id': f'input_{idx}',
                        'type': input_elem.get_attribute('type') or 'text',
                        'name': input_elem.get_attribute('name') or 'No name',
                        'placeholder': input_elem.get_attribute('placeholder') or '',
                        'required': input_elem.get_attribute('required') is not None
                    })
                except:
                    continue
        except Exception as e:
            print(f"Error extracting inputs: {str(e)}")
        return inputs

    def _get_basic_analysis(self, url: str) -> Dict:
        """
        Fallback method using requests and BeautifulSoup if Selenium fails

        Args:
            url: URL to analyze

        Returns:
            Basic website structure
        """
        try:
            response = requests.get(url, timeout=10)
            soup = BeautifulSoup(response.content, 'html.parser')

            structure = {
                'url': url,
                'title': soup.title.string if soup.title else 'No title',
                'links_count': len(soup.find_all('a')),
                'buttons_count': len(soup.find_all('button')) + len(soup.find_all('input', {'type': 'submit'})),
                'inputs_count': len(soup.find_all('input')),
                'forms_count': len(soup.find_all('form')),
                'images_count': len(soup.find_all('img')),
                'elements': {
                    'links': [],
                    'forms': [],
                    'buttons': [],
                    'inputs': []
                }
            }

            return structure

        except Exception as e:
            print(f"Error in basic analysis: {str(e)}")
            return {
                'url': url,
                'title': 'Error loading page',
                'links_count': 0,
                'buttons_count': 0,
                'inputs_count': 0,
                'forms_count': 0,
                'images_count': 0,
                'elements': {
                    'links': [],
                    'forms': [],
                    'buttons': [],
                    'inputs': []
                }
            }

    def close(self):
        """Close the WebDriver"""
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
