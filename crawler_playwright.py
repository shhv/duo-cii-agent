from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import os
import re

base_url = "https://docs.oort.io"
visited = set()
all_text = []

# Regex to detect release notes / changelog pages
skip_pattern = re.compile(r"release|changelog", re.IGNORECASE)

def crawl(url, page):
    if url in visited:
        return
    if "docs.oort.io" not in url:
        return
    if skip_pattern.search(url):
        print("Skipping release notes:", url)
        return

    print("Crawling:", url)
    visited.add(url)

    try:
        page.goto(url)
        page.wait_for_timeout(1000)  # wait 1 second for JS to render

        html = page.content()
        soup = BeautifulSoup(html, "html.parser")
        text = soup.get_text(separator="\n")
        all_text.append(text)

        # Find all internal links
        for link in soup.find_all("a", href=True):
            new_url = urljoin(base_url, link["href"])
            if new_url not in visited:
                crawl(new_url, page)

    except Exception as e:
        print("Error crawling:", url, e)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    crawl(base_url, page)
    browser.close()

# Save all text
os.makedirs("docs", exist_ok=True)
final_text = "\n".join(all_text)
with open("docs/cii_docs.txt", "w", encoding="utf-8") as f:
    f.write(final_text)

print("Crawled pages:", len(visited))
print("Total characters extracted:", len(final_text))