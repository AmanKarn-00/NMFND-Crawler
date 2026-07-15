import requests
from bs4 import BeautifulSoup
from crawler.parsers.base import BaseParser

class OnlineKhabarParser(BaseParser):
    def parse(self, url):
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        r = requests.get(url, headers=headers, timeout=20)
        r.raise_for_status()

        soup = BeautifulSoup(r.content, "html.parser")

        title = ""
        # OnlineKhabar usually has h1 or h2 for titles
        h1 = soup.find("h1")
        if h1:
            title = h1.get_text(strip=True)
        else:
            og_title = soup.find("meta", property="og:title")
            if og_title:
                title = og_title.get("content", "")

        paragraphs = []
        for p in soup.find_all("p"):
            text = p.get_text(" ", strip=True)
            if len(text) > 30:
                paragraphs.append(text)
        article = "\n".join(paragraphs)

        image = ""
        og = soup.find("meta", property="og:image")
        if og:
            image = og.get("content", "")

        return {
            "title": title,
            "article": article,
            "image_url": image,
            "source": "OnlineKhabar",
            "url": url
        }
