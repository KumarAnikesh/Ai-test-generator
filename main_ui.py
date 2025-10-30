# main_ui.py

import tkinter as tk
from tkinter import scrolledtext, filedialog
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from models.ai_engine import AITestEngine
from models.test_generator import TestCaseGenerator
import threading
import zipfile
import os
from datetime import datetime
from fpdf import FPDF
import subprocess
import tempfile
import json
import sys
import traceback
import re
import ast

class TestGeneratorApp(ttk.Window):
    def __init__(self, ai_engine, test_generator):
        super().__init__(themename="litera")
        
        self.ai_engine = ai_engine
        self.test_generator = test_generator
        self.generated_tests = []
        self.test_run_dir = None
        self.title("AI Test Case Generator ✨")
        self.geometry("1100x950")
        
        main_frame = ttk.Frame(self, padding="15")
        main_frame.pack(fill=BOTH, expand=True)

        input_frame = ttk.LabelFrame(main_frame, text=" 1. Enter Target Website URL ", padding="15")
        input_frame.pack(fill=X, pady=(0, 10))
        
        ttk.Label(input_frame, text="URL:").pack(side=LEFT, padx=(0, 10))
        self.url_entry = ttk.Entry(input_frame)
        self.url_entry.pack(side=LEFT, fill=X, expand=True, padx=(0, 15))
        
        self.generate_button = ttk.Button(input_frame, text="Analyze & Generate Tests", command=self.start_generation, bootstyle=SUCCESS)
        self.generate_button.pack(side=LEFT)

        feedback_frame = ttk.Frame(main_frame)
        feedback_frame.pack(fill=X, pady=(5, 10))
        self.status_label = ttk.Label(feedback_frame, text="Ready", font=("Helvetica", 10))
        self.status_label.pack(side=LEFT, padx=0)
        self.progress_bar = ttk.Progressbar(feedback_frame, mode='indeterminate', length=200)
        self.progress_bar.pack(side=LEFT, expand=True, fill=X, padx=10)

        results_frame = ttk.LabelFrame(main_frame, text=" 2. View Generated Tests ", padding="15")
        results_frame.pack(fill=BOTH, expand=True, pady=(0, 10))
        paned_window = ttk.PanedWindow(results_frame, orient=HORIZONTAL)
        paned_window.pack(fill=BOTH, expand=True)
        tree_frame = ttk.Frame(paned_window, padding=(0,0,10,0))
        columns = ('#', 'category', 'scenario')
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings', bootstyle=INFO)
        self.tree.heading('#', text='#'); self.tree.column('#', width=40, anchor=CENTER)
        self.tree.heading('category', text='Category'); self.tree.column('category', width=120)
        self.tree.heading('scenario', text='Test Scenario')
        self.tree.pack(fill=BOTH, expand=True)
        self.tree.bind('<<TreeviewSelect>>', self.on_test_select)
        paned_window.add(tree_frame, weight=1)
        code_frame = ttk.Frame(paned_window)
        ttk.Label(code_frame, text="Generated Code:").pack(anchor=W, pady=(0,5))
        self.code_view = scrolledtext.ScrolledText(code_frame, wrap=tk.WORD, height=10, font=("Courier New", 10))
        self.code_view.pack(fill=BOTH, expand=True)
        self.code_view.config(state="disabled")
        ttk.Button(code_frame, text="Copy Code", command=self.copy_code, bootstyle=SECONDARY).pack(anchor=E, pady=(5,0))
        paned_window.add(code_frame, weight=2)
        
        download_frame = ttk.LabelFrame(main_frame, text=" 3. Save Your Test Suite ", padding="15")
        download_frame.pack(fill=X, pady=(0, 10))
        self.zip_button = ttk.Button(download_frame, text="Download as .zip", command=self.download_as_zip, bootstyle=PRIMARY)
        self.zip_button.pack(side=LEFT, padx=(0, 5))
        self.zip_button.config(state="disabled")
        self.pdf_button = ttk.Button(download_frame, text="Download as .pdf", command=self.download_as_pdf, bootstyle=INFO)
        self.pdf_button.pack(side=LEFT)
        self.pdf_button.config(state="disabled")
        
        execution_frame = ttk.LabelFrame(main_frame, text=" 4. Execute & View Results ", padding="15")
        execution_frame.pack(fill=X)
        self.run_button = ttk.Button(execution_frame, text="▶ Run Tests", command=self.start_test_run, bootstyle=DANGER)
        self.run_button.pack(pady=(0,10))
        self.run_button.config(state="disabled")
        exec_columns = ('file', 'outcome', 'duration', 'error')
        self.exec_tree = ttk.Treeview(execution_frame, columns=exec_columns, show='headings', bootstyle=SUCCESS, height=5)
        self.exec_tree.heading('file', text='Test File'); self.exec_tree.column('file', width=200)
        self.exec_tree.heading('outcome', text='Outcome'); self.exec_tree.column('outcome', width=80, anchor=CENTER)
        self.exec_tree.heading('duration', text='Duration (s)'); self.exec_tree.column('duration', width=80, anchor=CENTER)
        self.exec_tree.heading('error', text='Details / Error')
        self.exec_tree.pack(fill=X)
        self.exec_tree.tag_configure('PASSED', background='#dff0d8')
        self.exec_tree.tag_configure('FAILED', background='#f2dede')

    def start_generation(self):
        self.url_entry.config(state="normal")
        self.generate_button.config(state="disabled")
        self.zip_button.config(state="disabled")
        self.pdf_button.config(state="disabled")
        self.run_button.config(state="disabled")
        self.status_label.config(text="Analyzing URL, please wait...")
        self.progress_bar.start()
        for item in self.tree.get_children(): self.tree.delete(item)
        self.code_view.config(state="normal"); self.code_view.delete(1.0, tk.END); self.code_view.config(state="disabled")
        threading.Thread(target=self.run_ai_processing, daemon=True).start()

    def run_ai_processing(self):
        url = self.url_entry.get()
        if not url:
            self.after(0, self.update_results_ui, [{"error": "URL cannot be empty."}])
            return
        self.generated_tests = self.test_generator.process_requirements(url)
        self.after(0, self.update_results_ui)

    def update_results_ui(self):
        self.progress_bar.stop()
        
        self.url_entry.config(state="normal")
        self.url_entry.focus_set()
        
        if not self.generated_tests or "error" in self.generated_tests[0]:
            self.status_label.config(text="Error!")
            error_info = self.generated_tests[0]['error'] if self.generated_tests else "Unknown error."
            self.code_view.config(state="normal"); self.code_view.insert(tk.END, f"An error occurred:\n{error_info}"); self.code_view.config(state="disabled")
        else:
            self.status_label.config(text=f"Complete! {len(self.generated_tests)} tests generated.")
            for i, test in enumerate(self.generated_tests):
                values = (i + 1, test.get('category', 'N/A'), test.get('scenario', 'N/A'))
                self.tree.insert('', tk.END, values=values)
            self.zip_button.config(state="normal")
            self.pdf_button.config(state="normal")
            self.run_button.config(state="normal")
            
        self.generate_button.config(state="normal")

    def validate_and_fix_test_code(self, code):
        """
        A more robust function to validate and automatically fix common errors
        in AI-generated Selenium code before attempting to run it.
        """
        if not code or not code.strip():
            print("Validation failed: Empty code")  # Debug logging
            return None

        # 1. Basic content validation
        if "def test_" not in code:
            print("Validation failed: No test function found")  # Debug logging
            return None

        # 2. Ensure all required imports are present
        required_imports = {
            "import pytest",
            "from selenium import webdriver",
            "from selenium.webdriver.common.by import By",
            "from selenium.webdriver.support.ui import WebDriverWait",
            "from selenium.webdriver.support import expected_conditions as EC"
        }
        
        present_imports = set()
        for imp in required_imports:
            if imp in code:
                present_imports.add(imp)
        
        missing_imports = required_imports - present_imports
        
        if missing_imports:
            print(f"Adding missing imports: {missing_imports}")  # Debug logging
            code = re.sub(r"^import pytest\s*\n", "", code, flags=re.MULTILINE)
            code = re.sub(r"^from selenium import.*\n", "", code, flags=re.MULTILINE)
            import_block = "\n".join(sorted(list(required_imports)))
            code = import_block + "\n\n" + code.lstrip()

        # 3. Fix test function signature
        def fix_signature(match):
            func_def_start = match.group(1)
            params = match.group(2)
            func_def_end = match.group(3)
            
            if 'driver' in re.split(r',\s*', params):
                return match.group(0)
            
            if not params.strip():
                return f"{func_def_start}driver{func_def_end}"
            else:
                return f"{func_def_start}driver, {params}{func_def_end}"

        code = re.sub(r"(def\s+test_\w+\()([^)]*)(\):)", fix_signature, code)

        # 4. Final syntax validation
        try:
            ast.parse(code)
            return code
        except SyntaxError as e:
            print(f"Validation failed: Syntax error - {str(e)}")  # Debug logging
            return None

    def start_test_run(self):
        self.run_button.config(state="disabled")
        self.status_label.config(text="Executing tests...")
        self.progress_bar.start()
        for item in self.exec_tree.get_children():
            self.exec_tree.delete(item)
        threading.Thread(target=self.execute_tests, daemon=True).start()

    def execute_tests(self):
        if not self.generated_tests:
            self.after(0, self.update_execution_results, {"error": "No tests to run."})
            return

        with tempfile.TemporaryDirectory() as temp_dir:
            report_path = os.path.join(temp_dir, "report.json")
            
            conftest_content = """import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="session")
def driver():
    options = Options()
    # options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver_instance = webdriver.Chrome(options=options)
    driver_instance.implicitly_wait(10)
    yield driver_instance
    driver_instance.quit()
"""
            with open(os.path.join(temp_dir, "conftest.py"), "w", encoding="utf-8") as f:
                f.write(conftest_content)

            valid_tests_written = 0
            for i, test in enumerate(self.generated_tests):
                print(f"\nProcessing test {i+1}:")  # Debug logging
                code_content = test.get('selenium_code', '')
                print(f"Original code length: {len(code_content)}")  # Debug logging
                
                fixed_code = self.validate_and_fix_test_code(code_content)
                if fixed_code:
                    print(f"Fixed code length: {len(fixed_code)}")  # Debug logging
                    category = test.get('category', 'misc').lower()
                    category = re.sub(r'[^\w]+', '_', category)
                    filename = f"test_{category}_{i+1}.py"
                    with open(os.path.join(temp_dir, filename), "w", encoding='utf-8') as f:
                        f.write(fixed_code)
                    valid_tests_written += 1
                else:
                    print(f"Test {i+1} validation failed")  # Debug logging
            
            print(f"\nTotal valid tests written: {valid_tests_written}")  # Debug logging
            
            if valid_tests_written == 0:
                self.after(0, self.update_execution_results, {"error": "No valid, runnable test scripts were generated."})
                return

            command = [sys.executable, "-m", "pytest", temp_dir, "--json-report", f"--json-report-file={report_path}"]
            result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')

            if os.path.exists(report_path):
                with open(report_path, "r", encoding="utf-8") as f:
                    report_data = json.load(f)
                self.after(0, self.update_execution_results, report_data)
            else:
                error_message = f"Pytest failed to generate a report. Error:\n{result.stderr}"
                self.after(0, self.update_execution_results, {"error": error_message})

    def parse_pytest_output(self, stdout, stderr):
        report = {"summary": {}, "tests": [], "error": f"Pytest failed to create a report.\nStderr: {stderr}\nStdout: {stdout}"}
        return report

    def update_execution_results(self, report):
        self.progress_bar.stop()
        self.run_button.config(state="normal")
        
        if "error" in report:
            self.status_label.config(text="Execution failed!")
            self.exec_tree.insert('', tk.END, values=("Execution Error", "FAIL", "0", report['error']), tags=('FAILED',))
            return
            
        if not report.get('tests'):
            self.status_label.config(text="No tests found or executed.")
            return
            
        summary = report.get('summary', {})
        passed = summary.get('passed', 0)
        failed = summary.get('failed', 0)
        total = summary.get('total', len(report.get('tests', [])))
        
        self.status_label.config(text=f"Execution complete: {passed} Passed, {failed} Failed, {total} Total")
        
        for test in report['tests']:
            filename = os.path.basename(test['nodeid'].split("::")[0])
            outcome = test['outcome'].upper()
            
            setup_duration = test.get('setup', {}).get('duration', 0)
            call_duration = test.get('call', {}).get('duration', 0)  
            teardown_duration = test.get('teardown', {}).get('duration', 0)
            total_duration = setup_duration + call_duration + teardown_duration
            duration = f"{total_duration:.2f}"
            
            error_details = ""
            if outcome == 'FAILED':
                longrepr = test.get('longrepr')
                if isinstance(longrepr, dict):
                    error_details = longrepr.get('reprcrash', {}).get('message', 'No error message.')
                else: error_details = str(longrepr)
            
            tag = 'PASSED' if outcome == 'PASSED' else 'FAILED'
            self.exec_tree.insert('', tk.END, values=(filename, outcome, duration, error_details), tags=(tag,))

    def on_test_select(self, event):
        selected_items = self.tree.selection()
        if not selected_items: return
            
        item_values = self.tree.item(selected_items[0], 'values')
        test_index = int(item_values[0]) - 1
        
        if 0 <= test_index < len(self.generated_tests):
            code = self.generated_tests[test_index].get('selenium_code', '# No code found.')
            fixed_code = self.validate_and_fix_test_code(code)
            display_code = fixed_code if fixed_code else code
            
            self.code_view.config(state="normal")
            self.code_view.delete(1.0, tk.END)
            self.code_view.insert(tk.END, display_code)
            self.code_view.config(state="disabled")

    def copy_code(self):
        code = self.code_view.get(1.0, tk.END).strip()
        if code:
            self.clipboard_clear(); self.clipboard_append(code)
            self.status_label.config(text="Code copied to clipboard!")

    def download_as_zip(self):
        if not self.generated_tests: return
        filepath = filedialog.asksaveasfilename(defaultextension=".zip", filetypes=[("Zip Files", "*.zip")], initialfile=f"test_suite_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip", title="Save Test Suite As...")
        if not filepath: self.status_label.config(text="Download cancelled."); return
        try:
            with zipfile.ZipFile(filepath, 'w') as zipf:
                conftest_content = """import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture(scope="session")
def driver():
    options = Options()
    # options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()
"""
                zipf.writestr("conftest.py", conftest_content)

                requirements_content = "selenium\npytest\npytest-json-report"
                zipf.writestr("requirements.txt", requirements_content)
                readme_content = "# AI-Generated Test Suite\n\nTo run:\n1. pip install -r requirements.txt\n2. pytest"
                zipf.writestr("README.md", readme_content)

                for i, test in enumerate(self.generated_tests):
                    code_content = self.validate_and_fix_test_code(test.get('selenium_code', ''))
                    if code_content:
                        # --- THIS IS THE FIX ---
                        # Sanitize the category name to ensure it's a valid part of a filename.
                        category = test.get('category', 'misc').lower()
                        category = re.sub(r'[^\w]+', '_', category) # Replace spaces/symbols with underscores
                        
                        filename = f"test_{category}_{i+1}.py"
                        zipf.writestr(filename, code_content)
            self.status_label.config(text=f"Test suite saved to {os.path.basename(filepath)}")
        except Exception as e: self.status_label.config(text=f"Error saving file: {e}")

    def download_as_pdf(self):
        if not self.generated_tests: return
        filepath = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Documents", "*.pdf")], initialfile=f"test_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf", title="Save Report As...")
        if not filepath: self.status_label.config(text="Download cancelled."); return
            
        try:
            pdf = FPDF(); pdf.set_auto_page_break(auto=True, margin=15); pdf.add_page()
            pdf.set_font("Helvetica", "B", size=18); pdf.cell(0, 10, "AI-Generated Test Suite Report", ln=True, align='C')
            pdf.set_font("Helvetica", size=10); pdf.cell(0, 10, f"Generated on: {datetime.now().strftime('%Y-%m-%d %H%M%S')}", ln=True, align='C'); pdf.ln(10)
            
            for i, test in enumerate(self.generated_tests):
                pdf.set_font("Helvetica", "B", size=12); pdf.cell(0, 8, f"Test Case {i+1}: {test.get('scenario', 'N/A')}", ln=True, border=1)
                pdf.set_font("Helvetica", "I", size=10); pdf.cell(0, 6, f"Category: {test.get('category', 'N/A')}", ln=True); pdf.ln(5)
                
                code = test.get('selenium_code', '# No code found.')
                fixed_code = self.validate_and_fix_test_code(code)
                display_code = fixed_code if fixed_code else code
                
                pdf.set_font("Courier", size=8)
                pdf.multi_cell(0, 5, display_code)
                pdf.ln(10)
                
            pdf.output(filepath)
            self.status_label.config(text=f"PDF report saved to {os.path.basename(filepath)}")
        except Exception as e: self.status_label.config(text=f"Error saving PDF: {e}")


if __name__ == "__main__":
    try:
        ai_engine = AITestEngine()
        test_generator = TestCaseGenerator(ai_engine)
        app = TestGeneratorApp(ai_engine, test_generator)
        app.mainloop()
    except Exception as e:
        print("--- A FATAL ERROR OCCURRED ON STARTUP ---")
        traceback.print_exc()
        input("\nPress Enter to exit...")