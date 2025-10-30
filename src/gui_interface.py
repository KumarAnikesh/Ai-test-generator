"""
GUI Interface Module
Tkinter-based GUI for AI Test Generator application
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import threading
import os
from datetime import datetime


class TestGeneratorGUI:
    def __init__(self, root, controller):
        """
        Initialize the GUI

        Args:
            root: Tkinter root window
            controller: Main application controller
        """
        self.root = root
        self.controller = controller
        self.root.title("AI-Based Automated Test Generator")
        self.root.geometry("1200x800")
        self.root.resizable(True, True)

        # Configure style
        self.style = ttk.Style()
        self.style.theme_use('clam')

        # Modern Color Palette
        self.bg_color = "#1a1a2e"  # Dark navy background
        self.secondary_bg = "#16213e"  # Darker shade
        self.card_bg = "#0f3460"  # Card background
        self.primary_color = "#00d4ff"  # Bright cyan
        self.accent_color = "#e94560"  # Coral red accent
        self.success_color = "#00ff88"  # Bright green
        self.warning_color = "#ffa600"  # Orange
        self.error_color = "#ff2e63"  # Bright red
        self.text_color = "#e8e8e8"  # Light gray text
        self.text_secondary = "#94a3b8"  # Muted text

        self.root.configure(bg=self.bg_color)

        # Configure ttk styles
        self._configure_styles()

        # Variables
        self.url_var = tk.StringVar()
        self.model_var = tk.StringVar(value="llama2")
        self.status_var = tk.StringVar(value="Ready")
        self.progress_var = tk.DoubleVar(value=0)

        self.test_cases = []
        self.test_results = []

        # Create GUI elements
        self.create_widgets()

    def _configure_styles(self):
        """Configure custom ttk styles"""
        # Frame styles
        self.style.configure('Card.TFrame', background=self.card_bg, relief='flat')
        self.style.configure('TFrame', background=self.bg_color)

        # LabelFrame styles
        self.style.configure('TLabelframe',
                           background=self.bg_color,
                           foreground=self.text_color,
                           borderwidth=2,
                           relief='solid')
        self.style.configure('TLabelframe.Label',
                           background=self.bg_color,
                           foreground=self.primary_color,
                           font=('Helvetica', 11, 'bold'))

        # Entry styles
        self.style.configure('TEntry',
                           fieldbackground=self.card_bg,
                           foreground=self.text_color,
                           borderwidth=2,
                           relief='flat')

        # Combobox styles
        self.style.configure('TCombobox',
                           fieldbackground=self.card_bg,
                           background=self.card_bg,
                           foreground=self.text_color,
                           arrowcolor=self.primary_color,
                           borderwidth=2,
                           relief='flat')
        self.style.map('TCombobox',
                      fieldbackground=[('readonly', self.card_bg)],
                      foreground=[('readonly', self.text_color)])

        # Label styles
        self.style.configure('TLabel',
                           background=self.bg_color,
                           foreground=self.text_secondary,
                           font=('Helvetica', 10))

        # Progressbar styles
        self.style.configure('TProgressbar',
                           background=self.primary_color,
                           troughcolor=self.card_bg,
                           borderwidth=0,
                           thickness=20)

    def create_widgets(self):
        """Create all GUI widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)

        # Title section with gradient effect simulation
        title_frame = tk.Frame(main_frame, bg=self.secondary_bg, relief='flat', bd=0)
        title_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 20))
        title_frame.columnconfigure(0, weight=1)

        title_label = tk.Label(
            title_frame,
            text="⚡ AI-Based Automated Test Generator",
            font=("Helvetica", 24, "bold"),
            bg=self.secondary_bg,
            fg=self.primary_color,
            pady=20
        )
        title_label.pack()

        subtitle_label = tk.Label(
            title_frame,
            text="Powered by Ollama AI • Automated Testing Made Simple",
            font=("Helvetica", 10),
            bg=self.secondary_bg,
            fg=self.text_secondary
        )
        subtitle_label.pack(pady=(0, 15))

        # Input section
        input_frame = ttk.LabelFrame(main_frame, text="⚙️  Configuration", padding="15")
        input_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        input_frame.columnconfigure(1, weight=1)

        # URL input
        url_label = ttk.Label(input_frame, text="🌐 Website URL:", font=('Helvetica', 10, 'bold'))
        url_label.grid(row=0, column=0, sticky=tk.W, padx=5, pady=8)
        url_entry = ttk.Entry(input_frame, textvariable=self.url_var, width=50, font=('Helvetica', 10))
        url_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=8)

        # Model selection
        model_label = ttk.Label(input_frame, text="🤖 AI Model:", font=('Helvetica', 10, 'bold'))
        model_label.grid(row=1, column=0, sticky=tk.W, padx=5, pady=8)
        model_combo = ttk.Combobox(
            input_frame,
            textvariable=self.model_var,
            values=["llama2", "llama3:8b", "mistral", "codellama"],
            state="readonly",
            font=('Helvetica', 10),
            width=20
        )
        model_combo.grid(row=1, column=1, sticky=tk.W, padx=5, pady=8)

        # Buttons frame
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=2, column=0, columnspan=2, pady=15)

        # Generate test cases button
        self.generate_btn = tk.Button(
            button_frame,
            text="1️⃣ Generate Test Cases",
            command=self.generate_test_cases,
            bg=self.primary_color,
            fg="#000000",
            font=("Helvetica", 11, "bold"),
            padx=20,
            pady=12,
            relief=tk.FLAT,
            borderwidth=0,
            cursor="hand2",
            activebackground="#00b8d4",
            activeforeground="#000000"
        )
        self.generate_btn.grid(row=0, column=0, padx=8)
        self._bind_button_hover(self.generate_btn, self.primary_color, "#00b8d4")

        # Execute tests button
        self.execute_btn = tk.Button(
            button_frame,
            text="2️⃣ Execute Tests",
            command=self.execute_tests,
            bg="#64748b",
            fg="#cbd5e1",
            font=("Helvetica", 11, "bold"),
            padx=20,
            pady=12,
            relief=tk.RIDGE,
            borderwidth=2,
            cursor="arrow",
            state=tk.DISABLED,
            disabledforeground="#cbd5e1",
            activebackground="#ff8c00",
            activeforeground="#000000",
            highlightthickness=2,
            highlightbackground="#475569",
            highlightcolor="#475569"
        )
        self.execute_btn.grid(row=0, column=1, padx=8)
        self.execute_btn._normal_bg = self.warning_color
        self.execute_btn._disabled_bg = "#64748b"
        self._bind_button_hover(self.execute_btn, self.warning_color, "#ff8c00")

        # Generate report button
        self.report_btn = tk.Button(
            button_frame,
            text="3️⃣ Generate Reports",
            command=self.generate_reports,
            bg="#64748b",
            fg="#cbd5e1",
            font=("Helvetica", 11, "bold"),
            padx=20,
            pady=12,
            relief=tk.RIDGE,
            borderwidth=2,
            cursor="arrow",
            state=tk.DISABLED,
            disabledforeground="#cbd5e1",
            activebackground="#00cc70",
            activeforeground="#000000",
            highlightthickness=2,
            highlightbackground="#475569",
            highlightcolor="#475569"
        )
        self.report_btn.grid(row=0, column=2, padx=8)
        self.report_btn._normal_bg = self.success_color
        self.report_btn._disabled_bg = "#64748b"
        self._bind_button_hover(self.report_btn, self.success_color, "#00cc70")

        # Clear button
        clear_btn = tk.Button(
            button_frame,
            text="🔄 Clear",
            command=self.clear_all,
            bg=self.accent_color,
            fg="white",
            font=("Helvetica", 11, "bold"),
            padx=20,
            pady=12,
            relief=tk.FLAT,
            borderwidth=0,
            cursor="hand2",
            activebackground="#d63850",
            activeforeground="white"
        )
        clear_btn.grid(row=0, column=3, padx=8)
        self._bind_button_hover(clear_btn, self.accent_color, "#d63850")

        # Progress bar
        progress_frame = ttk.Frame(main_frame)
        progress_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        progress_frame.columnconfigure(0, weight=1)

        # Progress bar with custom style
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            variable=self.progress_var,
            maximum=100,
            mode='determinate',
            length=400
        )
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=5, pady=5)

        # Status label with icon
        self.status_label = tk.Label(
            progress_frame,
            textvariable=self.status_var,
            font=("Helvetica", 10),
            bg=self.bg_color,
            fg=self.text_color,
            anchor='w'
        )
        self.status_label.grid(row=1, column=0, sticky=(tk.W, tk.E), padx=5, pady=(5, 0))

        # Output section
        output_frame = ttk.LabelFrame(main_frame, text="📋 Output / Logs", padding="15")
        output_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)

        # Output text area with dark theme
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            wrap=tk.WORD,
            width=100,
            height=20,
            font=("Consolas", 10),
            bg=self.secondary_bg,
            fg=self.text_color,
            insertbackground=self.primary_color,
            selectbackground=self.card_bg,
            selectforeground=self.text_color,
            relief=tk.FLAT,
            borderwidth=0
        )
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure text tags for colors
        self.output_text.tag_config("success", foreground=self.success_color, font=("Consolas", 10, "bold"))
        self.output_text.tag_config("error", foreground=self.error_color, font=("Consolas", 10, "bold"))
        self.output_text.tag_config("info", foreground=self.primary_color, font=("Consolas", 10, "bold"))
        self.output_text.tag_config("warning", foreground=self.warning_color, font=("Consolas", 10, "bold"))
        self.output_text.tag_config("header", foreground=self.text_color, font=("Consolas", 11, "bold"))

    def _bind_button_hover(self, button, normal_color, hover_color):
        """Bind hover effects to buttons"""
        def on_enter(e):
            if button['state'] != tk.DISABLED:
                button['background'] = hover_color

        def on_leave(e):
            if button['state'] != tk.DISABLED:
                button['background'] = normal_color

        button.bind("<Enter>", on_enter)
        button.bind("<Leave>", on_leave)

    def _enable_button(self, button):
        """Enable a button and restore its normal colors"""
        button.config(
            state=tk.NORMAL,
            cursor="hand2",
            relief=tk.FLAT,
            borderwidth=0
        )
        if hasattr(button, '_normal_bg'):
            button.config(bg=button._normal_bg, fg="#000000")

    def _disable_button(self, button):
        """Disable a button and set disabled colors"""
        button.config(
            state=tk.DISABLED,
            cursor="arrow",
            relief=tk.RIDGE,
            borderwidth=2
        )
        if hasattr(button, '_disabled_bg'):
            button.config(bg=button._disabled_bg, fg="#cbd5e1")

    def log_message(self, message: str, tag: str = ""):
        """
        Log a message to the output text area

        Args:
            message: Message to log
            tag: Tag for text formatting (success, error, info, header)
        """
        timestamp = datetime.now().strftime('%H:%M:%S')
        full_message = f"[{timestamp}] {message}\n"

        self.output_text.insert(tk.END, full_message, tag)
        self.output_text.see(tk.END)
        self.root.update_idletasks()

    def generate_test_cases(self):
        """Generate test cases using AI"""
        url = self.url_var.get().strip()
        model = self.model_var.get()

        if not url:
            messagebox.showerror("Error", "Please enter a website URL")
            return

        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
            self.url_var.set(url)

        # Disable buttons
        self.generate_btn.config(state=tk.DISABLED)
        self._disable_button(self.execute_btn)
        self._disable_button(self.report_btn)

        # Clear previous output
        self.output_text.delete(1.0, tk.END)

        # Start generation in a separate thread
        thread = threading.Thread(target=self._generate_test_cases_thread, args=(url, model))
        thread.daemon = True
        thread.start()

    def _generate_test_cases_thread(self, url: str, model: str):
        """Thread function for test case generation"""
        try:
            self.log_message("=" * 80, "header")
            self.log_message("STEP 1: GENERATING TEST CASES", "header")
            self.log_message("=" * 80, "header")

            self.status_var.set("Analyzing website...")
            self.progress_var.set(10)

            self.log_message(f"Target URL: {url}", "info")
            self.log_message(f"AI Model: {model}", "info")

            # Analyze website
            self.log_message("\nAnalyzing website structure...", "info")
            page_structure = self.controller.analyze_website(url)

            self.progress_var.set(40)
            self.log_message(f" Found {page_structure.get('links_count', 0)} links", "success")
            self.log_message(f" Found {page_structure.get('forms_count', 0)} forms", "success")
            self.log_message(f" Found {page_structure.get('buttons_count', 0)} buttons", "success")
            self.log_message(f" Page Title: {page_structure.get('title', 'N/A')}", "success")

            # Generate test cases
            self.status_var.set("Generating test cases with AI...")
            self.log_message("\nGenerating test cases using AI...", "info")

            self.test_cases = self.controller.generate_test_cases(url, page_structure, model)

            self.progress_var.set(100)

            if self.test_cases:
                self.log_message(f"\n Successfully generated {len(self.test_cases)} test cases!", "success")

                # Display test cases
                self.log_message("\n" + "=" * 80, "header")
                self.log_message("GENERATED TEST CASES:", "header")
                self.log_message("=" * 80, "header")

                for idx, tc in enumerate(self.test_cases, 1):
                    self.log_message(f"\nTest Case #{idx}:", "info")
                    self.log_message(f"  ID: {tc.get('test_id', 'N/A')}")
                    self.log_message(f"  Name: {tc.get('test_name', 'N/A')}")
                    self.log_message(f"  Type: {tc.get('test_type', 'N/A')}")
                    self.log_message(f"  Priority: {tc.get('priority', 'N/A').upper()}")
                    self.log_message(f"  Description: {tc.get('description', 'N/A')}")

                self.status_var.set("Test cases generated successfully!")
                self._enable_button(self.execute_btn)
                self._enable_button(self.report_btn)
            else:
                self.log_message("\n Failed to generate test cases", "error")
                self.status_var.set("Failed to generate test cases")

        except Exception as e:
            self.log_message(f"\n Error: {str(e)}", "error")
            self.status_var.set("Error occurred")

        finally:
            self.generate_btn.config(state=tk.NORMAL)
            self.progress_var.set(0)

    def execute_tests(self):
        """Execute generated test cases"""
        if not self.test_cases:
            messagebox.showerror("Error", "Please generate test cases first")
            return

        url = self.url_var.get().strip()

        # Disable buttons
        self.generate_btn.config(state=tk.DISABLED)
        self._disable_button(self.execute_btn)
        self._disable_button(self.report_btn)

        # Start execution in a separate thread
        thread = threading.Thread(target=self._execute_tests_thread, args=(url,))
        thread.daemon = True
        thread.start()

    def _execute_tests_thread(self, url: str):
        """Thread function for test execution"""
        try:
            self.log_message("\n" + "=" * 80, "header")
            self.log_message("STEP 2: EXECUTING TESTS", "header")
            self.log_message("=" * 80, "header")

            self.status_var.set("Executing tests...")
            self.log_message(f"\nExecuting {len(self.test_cases)} test cases...", "info")

            # Execute tests
            self.test_results = self.controller.execute_tests(self.test_cases, url, self.progress_callback)

            # Display results
            self.log_message("\n" + "=" * 80, "header")
            self.log_message("TEST EXECUTION RESULTS:", "header")
            self.log_message("=" * 80, "header")

            summary = self.controller.get_test_summary()

            self.log_message(f"\nTotal Tests: {summary['total_tests']}", "info")
            self.log_message(f"Passed: {summary['passed']}", "success")
            self.log_message(f"Failed: {summary['failed']}", "error")
            self.log_message(f"Success Rate: {summary['success_rate']}%", "info")
            self.log_message(f"Total Execution Time: {summary['total_execution_time']} seconds", "info")

            # Display individual results
            self.log_message("\nDetailed Results:", "header")
            for idx, result in enumerate(self.test_results, 1):
                status = result.get('status', 'FAIL')
                tag = "success" if status == "PASS" else "error"

                self.log_message(f"\n  Test #{idx}: {result.get('test_name', 'Unknown')}", "info")
                self.log_message(f"    Status: {status}", tag)
                self.log_message(f"    Execution Time: {result.get('execution_time', 0)}s")

                if result.get('error_message'):
                    self.log_message(f"    Error: {result.get('error_message')}", "error")

            self.status_var.set("Test execution completed!")
            self._enable_button(self.report_btn)

        except Exception as e:
            self.log_message(f"\n Error during execution: {str(e)}", "error")
            self.status_var.set("Error during execution")

        finally:
            self.generate_btn.config(state=tk.NORMAL)
            self._enable_button(self.execute_btn)
            self.progress_var.set(0)

    def progress_callback(self, current: int, total: int):
        """Callback for updating progress during test execution"""
        progress = (current / total) * 100
        self.progress_var.set(progress)
        self.status_var.set(f"Executing test {current}/{total}...")

    def generate_reports(self):
        """Generate PDF reports"""
        if not self.test_cases:
            messagebox.showerror("Error", "No test cases to report")
            return

        url = self.url_var.get().strip()

        try:
            self.log_message("\n" + "=" * 80, "header")
            self.log_message("STEP 3: GENERATING REPORTS", "header")
            self.log_message("=" * 80, "header")

            self.status_var.set("Generating reports...")
            self.progress_var.set(50)

            # Generate reports (PDF + HTML)
            report_paths = self.controller.generate_reports(url, self.test_cases, self.test_results)

            self.progress_var.set(100)

            self.log_message("\n Reports generated successfully!", "success")

            for report_type, path in report_paths.items():
                self.log_message(f"\n  {report_type}: {path}", "info")

            self.status_var.set("Reports generated!")

            # Ask to open HTML report
            html_path = report_paths.get('Interactive HTML Report')
            if html_path and messagebox.askyesno("Success", "Reports generated successfully!\n\nOpen interactive HTML report?"):
                import webbrowser
                webbrowser.open(f'file://{html_path}')

        except Exception as e:
            self.log_message(f"\n Error generating reports: {str(e)}", "error")
            self.status_var.set("Error generating reports")
            messagebox.showerror("Error", f"Failed to generate reports: {str(e)}")

        finally:
            self.progress_var.set(0)

    def open_reports_folder(self):
        """Open the reports folder"""
        reports_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "reports")

        if os.path.exists(reports_dir):
            if os.name == 'nt':  # Windows
                os.startfile(reports_dir)
            elif os.name == 'posix':  # macOS and Linux
                os.system(f'open "{reports_dir}"' if os.uname().sysname == 'Darwin' else f'xdg-open "{reports_dir}"')

    def clear_all(self):
        """Clear all data and reset the application"""
        self.url_var.set("")
        self.output_text.delete(1.0, tk.END)
        self.test_cases = []
        self.test_results = []
        self.status_var.set("Ready")
        self.progress_var.set(0)
        self._disable_button(self.execute_btn)
        self._disable_button(self.report_btn)
        self.log_message("Application reset", "info")
