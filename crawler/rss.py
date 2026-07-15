"""
============================================================
NMFND RSS Manager
Author : Sandesh Kunwar

Description:
    Reads RSS feeds and returns standardized article metadata.
============================================================
"""

import feedparser
from datetime import datetime


class RSSManager:

    def __init__(self):

        self.sources = {}

    # ------------------------------------------------------
    # Register RSS Source
    # ------------------------------------------------------

    def register(self, name, rss_url):

        self.sources[name] = rss_url

    # ------------------------------------------------------
    # Fetch Single Feed
    # ------------------------------------------------------

    def fetch(self, source):

        if source not in self.sources:
            raise ValueError(f"{source} not registered.")

        rss_url = self.sources[source]

        feed = feedparser.parse(rss_url)

        articles = []

        for entry in feed.entries:

            article = {

                "source": source,

                "title": entry.get("title", ""),

                "url": entry.get("link", ""),

                "published": entry.get("published", ""),

                "summary": entry.get("summary", "")

            }

            articles.append(article)

        return articles

    # ------------------------------------------------------
    # Fetch All Sources
    # ------------------------------------------------------

    def fetch_all(self):

        results = []

        for source in self.sources:

            try:

                news = self.fetch(source)

                results.extend(news)

                print(f"[OK] {source}: {len(news)} articles")

            except Exception as e:

                print(f"[X] {source}: {e}")

        return results


# ==========================================================
# Example
# ==========================================================

if __name__ == "__main__":

    rss = RSSManager()

    # BBC Nepali RSS
    rss.register(
        "BBC Nepali",
        "https://feeds.bbci.co.uk/nepali/rss.xml"
    )

    articles = rss.fetch_all()

    print()

    print("Total:", len(articles))

    print()

    for article in articles[:5]:

        print(article)