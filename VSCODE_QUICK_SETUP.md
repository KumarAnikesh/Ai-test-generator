# VS Code Quick Setup - 5 Minutes

Get the AI Test Generator running in VS Code in just 5 minutes!

## Step 1: Open in VS Code (30 seconds)

Choose ONE method:

### Option A: Using Command Line
```bash
cd ~/ai-test-generator
code .
```

### Option B: Using Workspace File (Recommended)
```bash
cd ~/ai-test-generator
code ai-test-generator.code-workspace
```

### Option C: From VS Code
1. Open VS Code
2. **File → Open Folder** (or **File → Open Workspace**)
3. Navigate to `ai-test-generator` folder
4. Click **Open**

## Step 2: Install Extensions (1 minute)

When you open the project, a popup will appear asking to install recommended extensions.

Click **"Install All"** or **"Show Recommendations"**

**Required Extension:**
- **Python** by Microsoft

The extension will install automatically. Wait for installation to complete.

## Step 3: Select Python Interpreter (30 seconds)

1. Look at the bottom-left corner of VS Code
2. Click on the Python version (or "Select Python Interpreter")
3. Choose **Python 3.8 or higher**

If you don't see Python versions:
- Press `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows)
- Type: `Python: Select Interpreter`
- Choose your Python installation

## Step 4: Install Dependencies (1 minute)

### Option A: Using VS Code Task
1. Press `Cmd+Shift+P` (macOS) or `Ctrl+Shift+P` (Windows)
2. Type: `Tasks: Run Task`
3. Select: **"Install Dependencies"**
4. Wait for installation to complete

### Option B: Using Terminal
1. Open terminal: Press `` Ctrl+` ``
2. Run:
   ```bash
   pip3 install -r requirements.txt
   ```

## Step 5: Run the Application (30 seconds)

### Option A: Quick Run (Keyboard Shortcut)
Press `Cmd+Shift+B` (macOS) or `Ctrl+Shift+B` (Windows)

### Option B: Debug Mode
1. Press **F5**
2. Or click the green play button in the top-right

### Option C: Using Task Menu
1. Press `Cmd+Shift+P`
2. Type: `Tasks: Run Task`
3. Select: **"Run AI Test Generator"**

## Done! 🎉

The Tkinter GUI should now appear. You're ready to generate test cases!

---

## What You Got

✓ **Syntax Highlighting** - Color-coded Python code  
✓ **IntelliSense** - Auto-completion and suggestions  
✓ **Debugging** - Set breakpoints with F9, debug with F5  
✓ **Tasks** - One-click commands for common operations  
✓ **Terminal** - Integrated terminal for commands  
✓ **Git Integration** - Source control (if using Git)  

---

## Next Steps

### Learn the Keyboard Shortcuts

**Essential:**
- `Cmd+Shift+B` / `Ctrl+Shift+B` - Run application
- `F5` - Start debugging
- `` Ctrl+` `` - Toggle terminal
- `Cmd+P` / `Ctrl+P` - Quick file open
- `Cmd+Shift+P` / `Ctrl+Shift+P` - Command palette

### Explore the Tasks

Press `Cmd+Shift+P` → `Tasks: Run Task`:
- **Run AI Test Generator** - Start the app
- **Check Ollama Status** - Verify Ollama is running
- **Open Reports Folder** - View generated PDFs
- **List Ollama Models** - See available AI models

### Enable Debugging

1. Open [src/main.py](src/main.py)
2. Click left of a line number to set a breakpoint (red dot)
3. Press **F5** to start debugging
4. Use debug controls:
   - **F10** - Step over
   - **F11** - Step into
   - **F5** - Continue

---

## Troubleshooting

### "Python interpreter not found"
1. Install Python 3.8+ from https://python.org
2. Restart VS Code
3. Select interpreter again

### "Module not found" errors
```bash
pip3 install -r requirements.txt
```

### Tasks not showing up
1. Close and reopen VS Code
2. Check `.vscode` folder exists
3. Reload window: `Cmd+Shift+P` → `Developer: Reload Window`

### Can't run the application
Make sure Ollama is installed and running:
```bash
ollama serve
```

---

## Full Documentation

For detailed VS Code features and customization:
- See [VSCODE_GUIDE.md](VSCODE_GUIDE.md)

For application usage:
- See [QUICKSTART.md](QUICKSTART.md)
- See [README.md](README.md)

---

## Quick Reference

| Action | Shortcut |
|--------|----------|
| Run App | `Cmd/Ctrl+Shift+B` |
| Debug | `F5` |
| Command Palette | `Cmd/Ctrl+Shift+P` |
| Terminal | `` Ctrl+` `` |
| Quick Open | `Cmd/Ctrl+P` |
| Save All | `Cmd/Ctrl+K S` |

**Happy Coding! 🚀**
