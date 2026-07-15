import feedparser
from crawler.parser_factory import ParserFactory

factory = ParserFactory()

# Fetch an OnlineKhabar link
ok_feed = feedparser.parse("https://english.onlinekhabar.com/feed")
if ok_feed.entries:
    ok_url = ok_feed.entries[0].link
else:
    ok_url = ""

# Fetch a Setopati link
setopati_feed = feedparser.parse("https://www.setopati.com/feed")
if setopati_feed.entries:
    setopati_url = setopati_feed.entries[0].link
else:
    setopati_url = ""

test_urls = [url for url in [ok_url, setopati_url] if url]

for url in test_urls:
    try:
        parser = factory.get_parser(url)
        news = parser.parse(url)
        print(f"\n[OK] Parsed: {news['title']}")
        print(f"Source: {news['source']}")
        print(f"Image: {news['image_url']}")
        print(f"Text Sample: {news['article'][:100]}...")
    except Exception as e:
        print(f"\n[X] Error for {url}: {e}")
