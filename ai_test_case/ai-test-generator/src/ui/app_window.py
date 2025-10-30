import tkinter as tk
from tkinter import messagebox
from src.models.ai_engine import AITestEngine

class AppWindow:
    def __init__(self, master):
        self.master = master
        master.title("AI Test Case Generator")

        self.label = tk.Label(master, text="Enter URL:")
        self.label.pack()

        self.url_entry = tk.Entry(master)
        self.url_entry.pack()

        self.generate_button = tk.Button(master, text="Generate Test Cases", command=self.generate_test_cases)
        self.generate_button.pack()

        self.result_text = tk.Text(master, height=15, width=50)
        self.result_text.pack()

        self.ai_engine = AITestEngine()

    def generate_test_cases(self):
        url = self.url_entry.get()
        if not url:
            messagebox.showwarning("Input Error", "Please enter a URL.")
            return

        try:
            result = self.ai_engine.generate_all_tests_from_url(url)
            self.result_text.delete(1.0, tk.END)  # Clear previous results
            self.result_text.insert(tk.END, str(result))  # Display the result
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = AppWindow(root)
    root.mainloop()