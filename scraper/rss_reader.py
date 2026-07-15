import feedparser

def fetch_articles(rss_url):

    feed = feedparser.parse(rss_url)

    articles = []

    for entry in feed.entries:

        articles.append({

            "title": entry.title,

            "url": entry.link,

            "published": entry.get("published","")

        })

    return articles


if __name__ == "__main__":

    rss = "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml"

    data = fetch_articles(rss)

    print(data[:5])