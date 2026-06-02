# AI Web Scraper

An AI-powered web scraper built with Python, Streamlit, Selenium, BeautifulSoup, and Ollama.

## Features

* Scrape website content
* Extract DOM content
* Parse and filter relevant information using Llama 3
* Simple Streamlit user interface

## Technologies Used

* Python
* Streamlit
* Selenium
* BeautifulSoup4
* LangChain
* Ollama
* Llama 3

## Installation

Clone the repository:

```bash
git clone https://github.com/pritam-5/AI_WEBSCRAPER_PROJECT.git
cd AI_WEBSCRAPER_PROJECT
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Ollama and download Llama 3:

```bash
ollama run llama3
```

## Run the Application

Start Ollama:

```bash
ollama run llama3
```

In another terminal:

```bash
streamlit run main.py
```

## Example

1. Enter a website URL.
2. Click "Scrape Website".
3. View extracted DOM content.
4. Enter a parsing instruction.
5. Click "Parse Content" to get AI-processed results.

## Project Structure

```text
AI_WEBSCRAPER_PROJECT/
│
├── main.py
├── parse.py
├── scrape.py
├── requirements.txt
└── README.md
```

## Author

Pritam Bera
