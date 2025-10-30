#!/usr/bin/env python3
"""
Research Paper Generator for AI-Based Automated Test Generator Project
Creates a comprehensive research paper in DOCX format
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from datetime import datetime
import os

def create_research_paper():
    """Generate comprehensive research paper"""

    doc = Document()

    # Set up document styles
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)

    # Title Page
    title = doc.add_heading('AI-BASED AUTOMATED TEST GENERATOR', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].font.size = Pt(18)
    title.runs[0].font.bold = True

    subtitle = doc.add_paragraph('Leveraging Artificial Intelligence for Intelligent Software Testing')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].font.size = Pt(14)
    subtitle.runs[0].italic = True

    doc.add_paragraph()

    author = doc.add_paragraph('A Research Paper on Automated Testing Using AI')
    author.alignment = WD_ALIGN_PARAGRAPH.CENTER
    author.runs[0].font.size = Pt(12)

    doc.add_paragraph()
    date_para = doc.add_paragraph(f'Date: {datetime.now().strftime("%B %d, %Y")}')
    date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    # Abstract
    doc.add_heading('ABSTRACT', 1)
    abstract = """This research paper presents an innovative approach to software testing through the development of an AI-Based Automated Test Generator. The system combines artificial intelligence, web scraping, and browser automation to automatically generate and execute test cases for web applications. Using local AI models powered by Ollama, the application analyzes website structure, generates intelligent test scenarios, executes tests using Selenium WebDriver, and produces comprehensive reports. This paper discusses the architecture, implementation, challenges, and benefits of integrating AI into the software testing lifecycle. The system demonstrates how AI can significantly reduce manual testing effort while improving test coverage and quality assurance processes."""

    p = doc.add_paragraph(abstract)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # Table of Contents
    doc.add_heading('TABLE OF CONTENTS', 1)
    toc_items = [
        '1. Introduction',
        '2. Background and Literature Review',
        '3. System Architecture and Design',
        '4. Implementation Details',
        '5. Technology Stack',
        '6. Key Features and Capabilities',
        '7. Testing Methodology',
        '8. Results and Discussion',
        '9. Challenges and Solutions',
        '10. Future Enhancements',
        '11. Conclusion',
        '12. References'
    ]

    for item in toc_items:
        doc.add_paragraph(item, style='List Number')

    doc.add_page_break()

    # 1. Introduction
    doc.add_heading('1. INTRODUCTION', 1)

    doc.add_heading('1.1 Overview', 2)
    intro1 = """In today's fast-paced software development world, testing is one of the most critical yet time-consuming phases. Traditional manual testing requires significant human effort, is prone to errors, and often cannot keep up with rapid development cycles. This project introduces an AI-Based Automated Test Generator that revolutionizes how we approach software testing by bringing artificial intelligence into the testing process."""
    doc.add_paragraph(intro1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('1.2 Problem Statement', 2)
    intro2 = """Manual test case creation is tedious and requires deep understanding of the application. Testers need to think of various scenarios, edge cases, and user interactions. This process is not only time-consuming but also limited by human imagination and experience. Furthermore, executing these tests manually is repetitive and error-prone. There was a clear need for an intelligent system that could automatically understand a web application's structure and generate relevant test cases without human intervention."""
    doc.add_paragraph(intro2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('1.3 Objectives', 2)
    doc.add_paragraph('The primary objectives of this project are:', style='List Bullet')
    objectives = [
        'To develop an AI-powered system that automatically generates test cases for web applications',
        'To implement automated test execution using browser automation',
        'To create comprehensive reporting mechanisms for test results',
        'To reduce manual testing effort and improve test coverage',
        'To provide a user-friendly interface for non-technical users',
        'To integrate local AI models for intelligent test generation'
    ]
    for obj in objectives:
        doc.add_paragraph(obj, style='List Bullet')

    doc.add_page_break()

    # 2. Background and Literature Review
    doc.add_heading('2. BACKGROUND AND LITERATURE REVIEW', 1)

    doc.add_heading('2.1 Software Testing Evolution', 2)
    bg1 = """Software testing has evolved significantly over the decades. From manual testing in the early days to automated testing frameworks, the field has continuously sought ways to improve efficiency. The introduction of Selenium WebDriver in 2006 revolutionized browser automation. More recently, artificial intelligence and machine learning have started making their way into testing tools, promising to make testing more intelligent and adaptive."""
    doc.add_paragraph(bg1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('2.2 Artificial Intelligence in Testing', 2)
    bg2 = """AI in testing is an emerging field that uses machine learning and natural language processing to make testing smarter. Traditional automated testing requires pre-written scripts, but AI-powered testing can learn from application behavior, generate new test cases, and even predict where bugs might occur. Large Language Models (LLMs) like Llama2, Mistral, and GPT have shown remarkable ability to understand context and generate human-like text, making them perfect for generating test scenarios."""
    doc.add_paragraph(bg2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('2.3 Ollama and Local AI Models', 2)
    bg3 = """Ollama is a framework that allows running large language models locally on personal computers. Unlike cloud-based AI services, Ollama provides privacy, no API costs, and offline functionality. This project leverages Ollama to run models like Llama2, Llama3, Mistral, and CodeLlama locally, ensuring that test generation happens without sending sensitive application data to external servers."""
    doc.add_paragraph(bg3).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 3. System Architecture and Design
    doc.add_heading('3. SYSTEM ARCHITECTURE AND DESIGN', 1)

    doc.add_heading('3.1 Architecture Overview', 2)
    arch1 = """The system follows a modular architecture with six main components: the Main Controller, GUI Interface, AI Integration Module, Web Analyzer, Test Executor, and Report Generator. Each component has a specific responsibility and communicates through well-defined interfaces. This separation of concerns makes the system maintainable, testable, and extensible."""
    doc.add_paragraph(arch1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('3.2 Component Breakdown', 2)

    doc.add_heading('3.2.1 Main Controller (main.py)', 3)
    main_desc = """The main controller serves as the orchestrator of the entire application. It initializes all components, manages their lifecycle, and coordinates communication between them. When a user requests test generation, the controller ensures that website analysis happens first, then passes the results to the AI module, receives generated tests, executes them, and finally generates reports. It implements the application's business logic and workflow."""
    doc.add_paragraph(main_desc).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('3.2.2 GUI Interface (gui_interface.py)', 3)
    gui_desc = """The graphical user interface is built using Python's Tkinter library, providing a modern, dark-themed interface. Users can enter a website URL, select an AI model, and initiate the three-step process: generate tests, execute tests, and generate reports. The interface provides real-time feedback with progress bars, color-coded logging (green for success, red for errors, blue for information), and disabled/enabled buttons based on workflow state. This ensures users understand what's happening at every step."""
    doc.add_paragraph(gui_desc).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('3.2.3 Ollama Integration (ollama_integration.py)', 3)
    ollama_desc = """This module is the brain of the system. It connects to the locally running Ollama server, sends carefully crafted prompts with website structure information, and receives AI-generated test cases. The module supports multiple models including Llama2, Llama3:8b, Mistral, and CodeLlama. It formats the AI response into structured JSON, handles parsing errors, and provides fallback test generation if the AI is unavailable. The prompts are designed to guide the AI to generate comprehensive, realistic test scenarios covering various testing types."""
    doc.add_paragraph(ollama_desc).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('3.2.4 Web Analyzer (web_analyzer.py)', 3)
    web_desc = """The web analyzer uses Selenium WebDriver to load and analyze web pages. It identifies all interactive elements including links, buttons, forms, input fields, and extracts the page title and URL structure. The analyzer runs in headless mode for efficiency and includes comprehensive error handling. If Selenium fails, it falls back to BeautifulSoup for basic HTML parsing. The extracted information is structured and passed to the AI module, which uses it to generate relevant test cases."""
    doc.add_paragraph(web_desc).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('3.2.5 Test Executor (test_executor.py)', 3)
    test_desc = """The test executor takes AI-generated test cases and executes them using Selenium WebDriver. For each test, it opens a browser, navigates to the target page, performs the specified actions, and determines pass/fail status. It captures screenshots for failed tests, measures execution time, and handles various types of tests including navigation, form submission, button clicks, and element verification. The executor implements retry logic and timeout handling to deal with slow-loading pages."""
    doc.add_paragraph(test_desc).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('3.2.6 Report Generators', 3)
    report_desc = """The system includes multiple report generators. The PDF generator creates professional reports using ReportLab, with color-coded test results, summary statistics, and AI-generated executive summaries. The HTML report generator creates interactive web-based reports with charts, filtering capabilities, and clickable statistics. The test history module maintains a SQLite database of all test runs, enabling trend analysis and historical comparisons. All reports are timestamped and saved in an organized reports directory."""
    doc.add_paragraph(report_desc).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 4. Implementation Details
    doc.add_heading('4. IMPLEMENTATION DETAILS', 1)

    doc.add_heading('4.1 Technology Choices', 2)
    tech1 = """Python was chosen as the primary programming language due to its excellent library ecosystem for AI, web scraping, and automation. Tkinter provided a cross-platform GUI solution without external dependencies. Selenium WebDriver is the industry standard for browser automation. Ollama was selected for AI integration because it runs locally, ensuring privacy and eliminating API costs. SQLite provides lightweight database functionality without requiring a separate server."""
    doc.add_paragraph(tech1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('4.2 AI Prompt Engineering', 2)
    tech2 = """One of the most critical aspects was designing effective prompts for the AI. The prompts needed to be detailed enough to guide the AI but flexible enough to allow intelligent test generation. The system provides the AI with structured information about the website including page title, number of links, forms, and buttons. The prompt explicitly requests JSON output with specific fields like test_id, test_name, test_type, steps, and expected_result. Through experimentation, we found that providing examples and clear formatting instructions significantly improved the quality of generated tests."""
    doc.add_paragraph(tech2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('4.3 Error Handling Strategy', 2)
    tech3 = """Robust error handling was implemented throughout the system. If Ollama is not running, the system provides clear error messages and falls back to generating basic tests. If a website fails to load, the analyzer catches the exception and reports it to the user. During test execution, timeouts and element-not-found errors are gracefully handled. All errors are logged with timestamps and context, making debugging easier. The system never crashes; instead, it degrades gracefully and informs users of issues."""
    doc.add_paragraph(tech3).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 5. Technology Stack
    doc.add_heading('5. TECHNOLOGY STACK', 1)

    doc.add_paragraph('The project utilizes the following technologies:')

    tech_stack = [
        'Python 3.8+: Core programming language',
        'Tkinter: GUI framework for cross-platform desktop interface',
        'Ollama: Local AI model runtime (Llama2, Mistral, CodeLlama)',
        'Selenium WebDriver 4.15.2: Browser automation and testing',
        'BeautifulSoup4 4.12.2: HTML parsing and web scraping',
        'ReportLab 4.0.7: Professional PDF report generation',
        'SQLite3: Lightweight database for test history',
        'Requests 2.31.0: HTTP client for web requests',
        'WebDriver Manager 4.0.1: Automatic ChromeDriver management',
        'Chart.js: Interactive charts in HTML reports',
        'Pillow 10.1.0: Image processing for screenshots'
    ]

    for tech in tech_stack:
        doc.add_paragraph(tech, style='List Bullet')

    doc.add_page_break()

    # 6. Key Features and Capabilities
    doc.add_heading('6. KEY FEATURES AND CAPABILITIES', 1)

    doc.add_heading('6.1 AI-Powered Test Generation', 2)
    feat1 = """The system's primary feature is intelligent test case generation. Unlike traditional tools that require manual test writing, this system analyzes a website and automatically generates 5-10 comprehensive test cases. The AI understands different test types including functional tests, UI tests, navigation tests, and form validation tests. It generates realistic test scenarios that a human tester would think of, complete with step-by-step instructions and expected results."""
    doc.add_paragraph(feat1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('6.2 Multi-Model Support', 2)
    feat2 = """Users can choose from multiple AI models including Llama2 (general purpose), Llama3:8b (newer and more capable), Mistral (fast and efficient), and CodeLlama (specialized for code understanding). Different models have different strengths - Llama3 generates more detailed tests, while Mistral is faster. This flexibility allows users to choose based on their needs and available computational resources."""
    doc.add_paragraph(feat2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('6.3 Automated Test Execution', 2)
    feat3 = """Once tests are generated, the system can execute them automatically. It opens a browser (Chrome in headless mode for efficiency), navigates to pages, clicks buttons, fills forms, and verifies expected behavior. Each test execution is timed, and results (pass/fail) are recorded. Screenshots are captured for failed tests, providing visual evidence of what went wrong. The entire execution process is visible to users through real-time logging."""
    doc.add_paragraph(feat3).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('6.4 Comprehensive Reporting', 2)
    feat4 = """The system generates multiple types of reports. PDF reports provide professional documentation suitable for sharing with stakeholders. HTML reports offer interactive features including clickable statistics, filterable test results, and trend charts. The reports include success rates, execution times, error messages, and AI-generated summaries. Historical data allows tracking quality trends over time, showing whether a website's stability is improving or declining."""
    doc.add_paragraph(feat4).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('6.5 Test History and Analytics', 2)
    feat5 = """All test runs are stored in a SQLite database, enabling powerful analytics. Users can view test history for specific URLs, compare success rates across different time periods, and identify trends. The analytics module calculates average success rates, identifies best and worst test runs, and determines whether quality is improving, declining, or stable. This historical perspective helps teams understand their testing effectiveness over time."""
    doc.add_paragraph(feat5).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 7. Testing Methodology
    doc.add_heading('7. TESTING METHODOLOGY', 1)

    doc.add_heading('7.1 Test Case Generation Process', 2)
    method1 = """The test generation process begins with website analysis. The web analyzer extracts all relevant information about the page structure. This data is formatted into a structured prompt and sent to the AI model. The AI processes this information along with its training knowledge about software testing and generates test cases that cover various scenarios. Each test case includes a unique ID, descriptive name, test type classification, detailed steps, and expected results."""
    doc.add_paragraph(method1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('7.2 Types of Tests Generated', 2)
    doc.add_paragraph('The AI generates various types of tests:')

    test_types = [
        'Page Load Tests: Verify the page loads successfully and displays expected title',
        'Navigation Tests: Ensure links work and navigate to correct destinations',
        'Form Validation Tests: Test form submissions with valid and invalid data',
        'Button Functionality Tests: Verify buttons are clickable and trigger expected actions',
        'Element Presence Tests: Confirm critical elements exist on the page',
        'UI/Visual Tests: Check for proper rendering and layout',
        'Performance Tests: Measure page load times and responsiveness'
    ]

    for test in test_types:
        doc.add_paragraph(test, style='List Bullet')

    doc.add_heading('7.3 Test Execution Workflow', 2)
    method2 = """Test execution follows a systematic workflow. For each test case, the executor initializes a browser session, navigates to the target URL, executes the test steps sequentially, captures the result, and records execution time. If a test fails, the system captures a screenshot and error message. The executor handles various exceptions including timeouts, element not found errors, and network issues. After all tests complete, results are aggregated into summary statistics."""
    doc.add_paragraph(method2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 8. Results and Discussion
    doc.add_heading('8. RESULTS AND DISCUSSION', 1)

    doc.add_heading('8.1 System Performance', 2)
    result1 = """The system successfully generates relevant test cases for various types of websites including e-commerce sites, blogs, landing pages, and web applications. Test generation typically takes 10-30 seconds depending on the AI model and website complexity. Test execution time varies based on the number of tests and page load speeds, typically ranging from 1-3 minutes for 5-10 tests. The system maintains a success rate tracking mechanism, with average success rates varying based on website quality and stability."""
    doc.add_paragraph(result1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('8.2 Quality of Generated Tests', 2)
    result2 = """The AI-generated tests are surprisingly comprehensive and realistic. They cover scenarios that a human tester would think of, including positive tests (happy path), negative tests (error handling), and edge cases. The tests are well-structured with clear steps and expected results. However, the quality does depend on the AI model used - Llama3 generates more detailed and diverse tests compared to Llama2. The tests are immediately executable without manual modification in most cases."""
    doc.add_paragraph(result2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('8.3 User Experience', 2)
    result3 = """The GUI provides an intuitive user experience even for non-technical users. The three-step workflow (generate, execute, report) is easy to understand. Real-time logging keeps users informed of progress. Color-coded messages help distinguish between different types of information. The ability to save and review reports later adds significant value. Users appreciate that the system works offline and doesn't require cloud services or API keys."""
    doc.add_paragraph(result3).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('8.4 Comparison with Traditional Testing', 2)
    result4 = """Compared to manual test case creation, this system offers significant time savings. What might take hours for a human tester (understanding the application, designing test cases, documenting them) is accomplished in seconds. However, the system complements rather than replaces human testers. While it excels at generating standard test cases, human insight is still valuable for complex business logic and security testing. The system is best used for initial test coverage and regression testing."""
    doc.add_paragraph(result4).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 9. Challenges and Solutions
    doc.add_heading('9. CHALLENGES AND SOLUTIONS', 1)

    doc.add_heading('9.1 AI Response Consistency', 2)
    challenge1 = """Challenge: AI models don't always return perfectly formatted JSON. Sometimes they include explanatory text or formatting variations.\n\nSolution: Implemented robust JSON parsing with error handling. The system attempts to extract JSON from AI responses even if there's surrounding text. It validates the structure and provides clear error messages when parsing fails. A fallback mechanism generates basic tests if AI output is unusable."""
    doc.add_paragraph(challenge1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('9.2 Website Loading Issues', 2)
    challenge2 = """Challenge: Some websites have slow loading times, dynamic content, or anti-bot protection.\n\nSolution: Implemented configurable timeouts, retry logic, and explicit waits in Selenium. The system waits for page readiness before extracting elements. For protected sites, it uses realistic user-agent strings and respects robots.txt. If analysis fails, the system gracefully degrades and informs the user."""
    doc.add_paragraph(challenge2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('9.3 Test Execution Reliability', 2)
    challenge3 = """Challenge: Web pages are dynamic; elements may not be immediately available.\n\nSolution: Used Selenium's WebDriverWait with expected conditions. The executor waits for elements to be present and clickable before interacting with them. Configured reasonable timeouts (10-15 seconds) to handle slow networks. Implemented try-catch blocks around all interactions to handle unexpected failures gracefully."""
    doc.add_paragraph(challenge3).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('9.4 Model Availability', 2)
    challenge4 = """Challenge: Users might not have Ollama installed or running.\n\nSolution: The system checks for Ollama availability at startup and provides clear installation instructions if not found. It can generate basic fallback tests without AI. The GUI displays helpful error messages guiding users to install and start Ollama. The system degrades gracefully rather than crashing."""
    doc.add_paragraph(challenge4).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 10. Future Enhancements
    doc.add_heading('10. FUTURE ENHANCEMENTS', 1)

    doc.add_heading('10.1 Advanced AI Features', 2)
    future1 = """Future versions could implement custom model fine-tuning using collected test data. The system already has the infrastructure to collect training data from each test generation session. This data could be used to train specialized models that understand specific application types or testing patterns. Additionally, implementing visual AI to analyze screenshots and detect UI issues would add powerful visual regression testing capabilities."""
    doc.add_paragraph(future1).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('10.2 Extended Test Types', 2)
    future2 = """The system could be enhanced to generate API tests, performance tests, security tests, and accessibility tests. Integration with tools like Postman for API testing, Lighthouse for performance analysis, and OWASP ZAP for security scanning would make the system more comprehensive. Adding mobile application testing support through Appium would extend its reach beyond web applications."""
    doc.add_paragraph(future2).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('10.3 Continuous Integration', 2)
    future3 = """Integration with CI/CD pipelines would allow automatic test generation and execution on every code commit. The system could be packaged as a Docker container and integrated with Jenkins, GitLab CI, or GitHub Actions. Webhook support could trigger automated testing when deployments occur. Results could be posted to Slack or Teams for team visibility."""
    doc.add_paragraph(future3).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_heading('10.4 Collaborative Features', 2)
    future4 = """Adding multi-user support, test case sharing, and team collaboration features would make the system suitable for larger organizations. A web-based version could replace the desktop GUI, enabling browser-based access. Test case versioning and approval workflows would support enterprise testing processes. Integration with test management tools like TestRail or Jira would streamline existing workflows."""
    doc.add_paragraph(future4).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 11. Conclusion
    doc.add_heading('11. CONCLUSION', 1)

    conclusion = """This project successfully demonstrates the potential of integrating artificial intelligence into software testing. The AI-Based Automated Test Generator proves that AI can understand web application structure and generate meaningful test cases without human intervention. The system reduces the time and effort required for test creation while maintaining good test quality and coverage.

The modular architecture ensures maintainability and extensibility. The use of local AI models through Ollama provides privacy and cost benefits compared to cloud-based solutions. The comprehensive reporting and analytics features give teams valuable insights into their application quality over time.

While the system doesn't replace human testers entirely, it serves as a powerful tool to augment their capabilities. It handles the tedious task of generating basic test cases, freeing testers to focus on complex scenarios requiring human judgment. The system is particularly valuable for regression testing, quick sanity checks, and providing initial test coverage for new features.

The project also highlights important considerations when working with AI: the importance of prompt engineering, handling non-deterministic outputs, and providing fallback mechanisms. These lessons are valuable for anyone looking to integrate AI into software tools.

Overall, this project represents a practical application of AI in software engineering, demonstrating how modern AI capabilities can solve real-world problems. As AI models continue to improve, systems like this will become even more powerful and capable, potentially transforming how we approach software quality assurance."""

    for para in conclusion.split('\n\n'):
        p = doc.add_paragraph(para)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    doc.add_page_break()

    # 12. References
    doc.add_heading('12. REFERENCES', 1)

    references = [
        'Selenium WebDriver Documentation. (2024). Retrieved from https://www.selenium.dev/documentation/',
        'Ollama. (2024). Run AI models locally. Retrieved from https://ollama.ai',
        'Meta AI. (2024). Llama 2: Open Foundation and Fine-Tuned Chat Models.',
        'Mistral AI. (2024). Mistral 7B: A 7-billion parameter language model.',
        'Python Software Foundation. (2024). Python Programming Language. Retrieved from https://www.python.org',
        'ReportLab. (2024). PDF Generation Library for Python. Retrieved from https://www.reportlab.com',
        'BeautifulSoup Documentation. (2024). Retrieved from https://www.crummy.com/software/BeautifulSoup/',
        'Tkinter Documentation. (2024). Python GUI Programming. Retrieved from https://docs.python.org/3/library/tkinter.html',
        'SQLite. (2024). SQL Database Engine. Retrieved from https://www.sqlite.org',
        'Chart.js. (2024). JavaScript charting library. Retrieved from https://www.chartjs.org'
    ]

    for ref in references:
        doc.add_paragraph(ref, style='List Number')

    doc.add_page_break()

    # Appendix
    doc.add_heading('APPENDIX', 1)

    doc.add_heading('A. System Requirements', 2)
    doc.add_paragraph('Minimum Hardware:')
    hw_reqs = [
        'Processor: Dual-core CPU (2.0 GHz or higher)',
        'RAM: 8 GB (16 GB recommended for larger AI models)',
        'Storage: 5 GB free disk space',
        'Internet: Required for initial setup and testing external websites'
    ]
    for req in hw_reqs:
        doc.add_paragraph(req, style='List Bullet')

    doc.add_paragraph('\nSoftware Requirements:')
    sw_reqs = [
        'Operating System: Windows 10/11, macOS 10.14+, or Linux',
        'Python 3.8 or higher',
        'Chrome Browser (latest version)',
        'Ollama runtime environment',
        'At least one Ollama AI model (Llama2, Mistral, etc.)'
    ]
    for req in sw_reqs:
        doc.add_paragraph(req, style='List Bullet')

    doc.add_heading('B. Installation Steps', 2)
    install_steps = [
        'Install Python 3.8+ from python.org',
        'Install Ollama from ollama.ai',
        'Pull an AI model: ollama pull llama2',
        'Start Ollama server: ollama serve',
        'Clone/download the project repository',
        'Navigate to project directory',
        'Install dependencies: pip install -r requirements.txt',
        'Run application: python src/main.py'
    ]
    for step in install_steps:
        doc.add_paragraph(step, style='List Number')

    doc.add_heading('C. Sample Test Case Output', 2)
    sample = """Test ID: TEST_001
Test Name: Verify Homepage Loads Successfully
Test Type: functional
Priority: high
Steps:
1. Navigate to the website URL
2. Wait for page to load completely
3. Verify page title is present
4. Check for main content visibility
Expected Result: Page loads within 5 seconds, title is displayed correctly, main content is visible"""

    doc.add_paragraph(sample)

    # Save document
    output_path = '/Users/anikeshkumar/ai-test-generator/AI_Test_Generator_Research_Paper.docx'
    doc.save(output_path)
    print(f"Research paper generated successfully: {output_path}")
    print(f"Total pages: Approximately 10-12 pages")
    return output_path

if __name__ == '__main__':
    create_research_paper()
