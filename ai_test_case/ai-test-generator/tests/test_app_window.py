import unittest
from src.ui.app_window import AppWindow

class TestAppWindow(unittest.TestCase):
    def setUp(self):
        self.app = AppWindow()

    def test_window_title(self):
        self.assertEqual(self.app.title(), "AI Test Case Generator")

    def test_button_exists(self):
        self.assertIsNotNone(self.app.some_button)

    def test_entry_field_exists(self):
        self.assertIsNotNone(self.app.input_field)

    def test_generate_button_functionality(self):
        self.app.input_field.insert(0, "https://example.com")
        self.app.generate_button.invoke()
        self.assertTrue(self.app.output_display.get("1.0", "end-1c") != "")

if __name__ == "__main__":
    unittest.main()