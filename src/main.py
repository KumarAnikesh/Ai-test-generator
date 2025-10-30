"""
Main Application Module
Orchestrates all components of the AI Test Generator
"""

import tkinter as tk
from gui_interface import TestGeneratorGUI
from ollama_integration import OllamaTestGenerator
from web_analyzer import WebsiteAnalyzer
from test_executor import TestExecutor
from pdf_generator import PDFReportGenerator
from test_history import TestHistoryManager
from html_report_generator import HTMLReportGenerator
from typing import List, Dict
import os


class TestGeneratorController:
    """Main controller for the AI Test Generator application"""

    def __init__(self):
        """Initialize the controller and all components"""
        self.ollama_generator = None
        self.web_analyzer = None
        self.test_executor = None
        self.pdf_generator = None
        self.history_manager = TestHistoryManager()
        self.html_generator = HTMLReportGenerator()

        self.current_model = "llama2"

        # Get reports directory
        self.reports_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")

    def initialize_components(self, model_name: str):
        """
        Initialize all components

        Args:
            model_name: Name of the Ollama model to use
        """
        self.current_model = model_name
        self.ollama_generator = OllamaTestGenerator(model_name=model_name)
        self.web_analyzer = WebsiteAnalyzer()
        self.test_executor = TestExecutor()
        self.pdf_generator = PDFReportGenerator(output_dir=self.reports_dir)

    def analyze_website(self, url: str) -> Dict:
        """
        Analyze a website and extract its structure

        Args:
            url: URL of the website to analyze

        Returns:
            Dictionary containing website structure
        """
        if not self.web_analyzer:
            self.web_analyzer = WebsiteAnalyzer()

        try:
            structure = self.web_analyzer.analyze_website(url)
            return structure
        except Exception as e:
            print(f"Error analyzing website: {str(e)}")
            raise

    def generate_test_cases(self, url: str, page_structure: Dict, model_name: str) -> List[Dict]:
        """
        Generate test cases using AI

        Args:
            url: Website URL
            page_structure: Website structure dictionary
            model_name: Ollama model name

        Returns:
            List of test case dictionaries
        """
        if not self.ollama_generator or self.current_model != model_name:
            self.initialize_components(model_name)

        try:
            # Check if Ollama is available
            if not self.ollama_generator.check_ollama_available():
                print("Warning: Ollama not available. Using fallback test generation.")

            test_cases = self.ollama_generator.generate_test_cases(url, page_structure)

            return test_cases
        except Exception as e:
            print(f"Error generating test cases: {str(e)}")
            raise

    def execute_tests(self, test_cases: List[Dict], url: str, progress_callback=None) -> List[Dict]:
        """
        Execute test cases

        Args:
            test_cases: List of test case dictionaries
            url: Website URL
            progress_callback: Optional callback function for progress updates

        Returns:
            List of test result dictionaries
        """
        if not self.test_executor:
            self.test_executor = TestExecutor()

        try:
            results = []
            total_tests = len(test_cases)

            for idx, test_case in enumerate(test_cases, 1):
                result = self.test_executor.execute_single_test(test_case, url)
                results.append(result)

                if progress_callback:
                    progress_callback(idx, total_tests)

            # Store results in the executor for summary generation
            self.test_executor.test_results = results

            # Save to database
            summary = self.get_test_summary()
            self.history_manager.save_test_run(url, test_cases, results, summary, self.current_model)

            return results
        except Exception as e:
            print(f"Error executing tests: {str(e)}")
            raise

    def get_test_summary(self) -> Dict:
        """
        Get test execution summary

        Returns:
            Dictionary with test summary statistics
        """
        if not self.test_executor:
            return {
                'total_tests': 0,
                'passed': 0,
                'failed': 0,
                'success_rate': 0,
                'total_execution_time': 0
            }

        return self.test_executor.get_test_summary()

    def generate_reports(self, url: str, test_cases: List[Dict], test_results: List[Dict] = None) -> Dict:
        """
        Generate PDF reports

        Args:
            url: Website URL
            test_cases: List of test case dictionaries
            test_results: Optional list of test result dictionaries

        Returns:
            Dictionary with report file paths
        """
        if not self.pdf_generator:
            self.pdf_generator = PDFReportGenerator(output_dir=self.reports_dir)

        report_paths = {}

        try:
            # Generate test cases report
            ai_summary = ""
            if self.ollama_generator:
                try:
                    ai_summary = "Test cases generated using AI-powered analysis of the website structure."
                except:
                    pass

            tc_report_path = self.pdf_generator.generate_test_case_report(
                test_cases=test_cases,
                url=url,
                ai_summary=ai_summary
            )
            report_paths['Test Cases Report'] = tc_report_path

            # Generate test results report if results are available
            if test_results and len(test_results) > 0:
                summary = self.get_test_summary()

                # Try to generate AI summary for results
                results_summary = ""
                if self.ollama_generator:
                    try:
                        results_summary = self.ollama_generator.generate_test_report_summary(test_results)
                    except:
                        results_summary = f"Test execution completed with {summary['passed']}/{summary['total_tests']} tests passed."

                tr_report_path = self.pdf_generator.generate_test_results_report(
                    test_results=test_results,
                    summary=summary,
                    url=url,
                    ai_summary=results_summary
                )
                report_paths['Test Results Report (PDF)'] = tr_report_path

                # Generate HTML report with analytics
                analytics = self.history_manager.get_analytics(url=url, days=30)
                html_report_path = self.html_generator.generate_test_report(
                    url=url,
                    test_cases=test_cases,
                    test_results=test_results,
                    summary=summary,
                    analytics=analytics
                )
                report_paths['Interactive HTML Report'] = html_report_path

            return report_paths
        except Exception as e:
            print(f"Error generating PDF reports: {str(e)}")
            raise

    def cleanup(self):
        """Cleanup resources"""
        if self.web_analyzer:
            self.web_analyzer.close()

        if self.test_executor:
            self.test_executor.close()


def main():
    """Main entry point for the application"""
    # Create the main window
    root = tk.Tk()

    # Create controller
    controller = TestGeneratorController()

    # Create GUI
    gui = TestGeneratorGUI(root, controller)

    # Add cleanup on window close
    def on_closing():
        controller.cleanup()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_closing)

    # Display welcome message
    gui.log_message("=" * 80, "header")
    gui.log_message("Welcome to AI-Based Automated Test Generator", "header")
    gui.log_message("=" * 80, "header")
    gui.log_message("\nInstructions:", "info")
    gui.log_message("1. Enter a website URL")
    gui.log_message("2. Select an Ollama model (ensure Ollama is running)")
    gui.log_message("3. Click 'Generate Test Cases' to analyze and create tests")
    gui.log_message("4. Click 'Execute Tests' to run the generated tests")
    gui.log_message("5. Click 'Generate PDF Reports' to create detailed reports")
    gui.log_message("\nNote: Make sure Ollama is installed and running on your system.", "info")
    gui.log_message("Visit: https://ollama.ai for installation instructions\n", "info")

    # Start the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    main()
