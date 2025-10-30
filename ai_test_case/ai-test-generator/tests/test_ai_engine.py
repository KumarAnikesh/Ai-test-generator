import unittest
from src.models.ai_engine import AITestEngine

class TestAITestEngine(unittest.TestCase):

    def setUp(self):
        self.engine = AITestEngine()

    def test_scrape_and_simplify_html(self):
        url = "https://example.com"
        result = self.engine.scrape_and_simplify_html(url)
        self.assertIsInstance(result, str)
        self.assertNotIn("Error:", result)

    def test_generate_all_tests_from_url(self):
        url = "https://example.com"
        result = self.engine.generate_all_tests_from_url(url)
        self.assertIsInstance(result, dict)
        self.assertIn("functional_tests", result)
        self.assertIn("edge_cases", result)
        self.assertIn("negative_tests", result)

    def test_analyze_requirements(self):
        requirements = "User should be able to log in with valid credentials."
        result = self.engine.analyze_requirements(requirements)
        self.assertIsInstance(result, dict)
        self.assertIn("positive_scenarios", result)
        self.assertIn("negative_scenarios", result)

if __name__ == '__main__':
    unittest.main()