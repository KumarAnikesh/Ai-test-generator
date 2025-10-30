# create_dataset.py

import json
from tqdm import tqdm
from openai import OpenAI 
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

# --- Configuration ---
# This is an expanded and categorized list of URLs to create a diverse dataset.
# The more variety you add, the better your final model will be.
URLS_TO_PROCESS = [
    # == Category: Authentication & Login Forms ==
    "https://github.com/login",
    "https://www.saucedemo.com/",
    "http://uitestingplayground.com/sampleapp",
    "https://the-internet.herokuapp.com/login",
    "https://www.reddit.com/login/",
    "https://www.instagram.com/accounts/login/",

    # == Category: Search & Input Forms ==
    "https://www.google.com",
    "https://www.wikipedia.org/",
    "http://uitestingplayground.com/textinput",

    # == Category: General Content & Scraping Practice ==
    "https://quotes.toscrape.com/",
    "http://books.toscrape.com/",

    # == Category: Basic Interactive Elements ==
    "https://the-internet.herokuapp.com/checkboxes",
    "https://the-internet.herokuapp.com/dropdown",
    "https://the-internet.herokuapp.com/hovers",
    "http://uitestingplayground.com/buttons",
]

OUTPUT_FILE = "dataset_local.jsonl"
LOCAL_MODEL_NAME = "llama3:8b" # The Ollama model you are running

# Configure the client to connect to your local Ollama server
try:
    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama" 
    )
except Exception as e:
    print(f"Error: Could not connect to local Ollama server. Is it running? Error: {e}")
    client = None

def scrape_and_simplify_html(url: str) -> str:
    """
    Uses Selenium to open a URL and BeautifulSoup to extract a simplified
    version of the HTML containing only interactive elements.
    """
    try:
        print(f"Scraping URL: {url}")
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
        
        driver.get(url)
        time.sleep(2)
        
        soup = BeautifulSoup(driver.page_source, "lxml")
        driver.quit()

        tags = soup.find_all(['button', 'input', 'a', 'textarea', 'select'])
        
        simplified_html = ""
        for tag in tags:
            attrs = {key: value for key, value in tag.attrs.items() if key in ['id', 'name', 'class', 'type', 'placeholder', 'href', 'aria-label', 'role']}
            tag_name = tag.name
            tag_text = tag.get_text(strip=True)
            
            simplified_html += f"<{tag_name} "
            simplified_html += " ".join([f'{key}="{value}"' for key, value in attrs.items()])
            simplified_html += f">{tag_text}</{tag_name}>\n"
        
        print("Scraping and simplification complete.")
        return simplified_html
    except Exception as e:
        print(f"Error during scraping: {e}")
        return f"Error: Could not scrape the URL. {e}"

def create_dataset_entry(url):
    """
    Scrapes a URL, uses the LOCAL AI to generate a test suite,
    and formats it for fine-tuning.
    """
    simplified_html = scrape_and_simplify_html(url)
    if simplified_html.startswith("Error"):
        print(f"Skipping {url} due to scraping error: {simplified_html}")
        return None

    prompt = f"""
    You are an expert QA automation engineer. Your task is to create a test suite for a webpage.
    Analyze the following simplified HTML and generate a response in a single, valid JSON object.
    The JSON must contain keys: "functional_tests", "edge_cases", and "negative_tests".
    Each key must be a list of objects, where each object has keys: "scenario", "steps", "expected_result", and "selenium_code".
    The "selenium_code" must be a complete, runnable Python script using pytest and selenium.

    Simplified HTML from {url}:
    ```html
    {simplified_html}
    ```
    """

    try:
        print(f"Generating ideal completion for {url} using local model...")
        response = client.chat.completions.create(
            model=LOCAL_MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        
        completion_str = response.choices[0].message.content
        
        dataset_prompt = (
            "As an expert QA engineer, analyze the following simplified HTML from the URL '{url}' "
            "and generate a complete test suite in a single, valid JSON object.\n\n"
            "**Simplified HTML:**\n"
            "```html\n{html}\n```"
        ).format(url=url, html=simplified_html)

        return {"prompt": dataset_prompt, "completion": completion_str}

    except Exception as e:
        print(f"An unexpected error occurred with the local model for {url}: {e}")
        return None

def main():
    if not client:
        return
        
    print("Starting dataset generation process using local LLM...")
    with open(OUTPUT_FILE, 'w') as f:
        for url in tqdm(URLS_TO_PROCESS, desc="Processing URLs"):
            dataset_entry = create_dataset_entry(url)
            
            if dataset_entry:
                try:
                    json.loads(dataset_entry['completion'])
                    f.write(json.dumps(dataset_entry) + "\n")
                except json.JSONDecodeError:
                    print(f"Skipping {url} because the local model did not return valid JSON.")

    print(f"\nDataset creation complete. {OUTPUT_FILE} has been created.")

if __name__ == "__main__":
    main()