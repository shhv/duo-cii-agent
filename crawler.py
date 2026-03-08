import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

base_url = "https://docs.oort.io"
visited = set()
all_text = []

def crawl(url):
    if url in visited:
        return

    if "docs.oort.io" not in url:
        return

    print("Crawling:", url)

    visited.add(url)

    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")

        page_text = soup.get_text()
        all_text.append(page_text)

        for link in soup.find_all("a", href=True):
            new_url = urljoin(base_url, link["href"])

            if new_url not in visited and "docs.oort.io" in new_url:
                crawl(new_url)

    except Exception as e:
        print("Error:", e)


crawl(base_url)

final_text = "\n".join(all_text)

with open("docs/cii_docs.txt", "w", encoding="utf-8") as f:
    f.write(final_text)

print("Total characters:", len(final_text))
print("Pages crawled:", len(visited))