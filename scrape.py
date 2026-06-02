from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup


# -----------------------------
# 1. SCRAPE WEBSITE (FIXED)
# -----------------------------
def scrape_website(website):
    print("Launching Chrome...")

    options = Options()

    # optional: run without opening browser window
    # options.add_argument("--headless=new")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    try:
        driver.get(website)
        print("Website loaded")

        html = driver.page_source
        return html

    finally:
        driver.quit()


# -----------------------------
# 2. EXTRACT BODY CONTENT
# -----------------------------
def extract_body_content(html_content):
    soup = BeautifulSoup(html_content, "html.parser")
    body_content = soup.body

    if body_content:
        return str(body_content)

    return ""


# -----------------------------
# 3. CLEAN CONTENT
# -----------------------------
def clean_body_content(body_content):
    soup = BeautifulSoup(body_content, "html.parser")

    # remove scripts and styles
    for script_or_style in soup(["script", "style"]):
        script_or_style.extract()

    cleaned_content = soup.get_text(separator="\n")

    cleaned_content = "\n".join(
        line.strip()
        for line in cleaned_content.splitlines()
        if line.strip()
    )

    return cleaned_content


# -----------------------------
# 4. SPLIT LARGE TEXT INTO CHUNKS
# -----------------------------
def split_dom_content(dom_content, max_length=6000):
    return [
        dom_content[i:i + max_length]
        for i in range(0, len(dom_content), max_length)
    ]