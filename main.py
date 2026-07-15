"""
============================================================
NMFND Dataset Builder

Main Pipeline

Queue Processing
 ↓
Parser
 ↓
Image Downloader
 ↓
SQLite Database

Author : Sandesh Kunwar
============================================================
"""

from pathlib import Path
import time
import random
from datetime import datetime

from crawler.parser_factory import ParserFactory
from crawler.downloader import ImageDownloader
from database.database import Database


def main():

    print("=" * 60)
    print("NMFND DATASET BUILDER (QUEUE PROCESSOR)")
    print("=" * 60)

    # --------------------------------------------------
    # Initialize Components
    # --------------------------------------------------

    parser_factory = ParserFactory()
    downloader = ImageDownloader("data/images/real")
    db = Database()

    # --------------------------------------------------
    # Process Queue
    # --------------------------------------------------

    while True:
        # Check if we've reached the target balance of 4420 real news items
        real_count = db.conn.execute("SELECT count(*) FROM news WHERE label='Real'").fetchone()[0]
        if real_count >= 4420:
            print("\n" + "=" * 60)
            print("[*] BALANCED DATASET ACHIEVED!")
            print(f"[*] Reached target of {real_count} Real News articles to match Fake News.")
            print("=" * 60 + "\n")
            break

        urls_to_process = db.get_unvisited_urls(limit=50)
        
        if not urls_to_process:
            print("[*] Queue is empty. Run discover.py to find more URLs.")
            break

        print(f"\n[*] Processing batch of {len(urls_to_process)} URLs from queue...\n")

        for row in urls_to_process:
            queue_id = row['id']
            source = row['source']
            url = row['url']
            
            # Determine label based on source
            label = "Fake" if "FactCheck" in source else "Real"

            try:
                # Skip duplicate articles
                if db.article_exists(url):
                    print(f"[SKIP] Already exists: {url}")
                    db.mark_url_visited(queue_id, error="Duplicate")
                    continue

                parser = parser_factory.get_parser(url)
                news = parser.parse(url)

                # ------------------------------------------
                # Download Image
                # ------------------------------------------
                article_number = db.total_articles() + 1
                image_filename = f"{article_number:06}.jpg"
                local_path = downloader.download(news["image_url"], article_number)

                if local_path:
                    image_name = Path(local_path).name
                else:
                    image_name = ""

                # ------------------------------------------
                # Save to Database
                # ------------------------------------------
                success = db.insert_news(
                    source=news["source"],
                    url=url,
                    title=news["title"],
                    article=news["article"],
                    image_name=image_name,
                    image_url=news["image_url"],
                    publish_date=datetime.now().isoformat(),
                    category="",
                    label=label
                )

                if success:
                    print(f"[OK] Saved : {news['title']}")
                    db.mark_url_visited(queue_id)
                else:
                    print(f"[X] Duplicate DB : {news['title']}")
                    db.mark_url_visited(queue_id, error="Duplicate")

            except Exception as e:
                print(f"[ERROR] {e} | URL: {url}")
                db.log(
                    source=source,
                    url=url,
                    status="ERROR",
                    message=str(e)
                )
                db.mark_url_visited(queue_id, error=str(e))

            # Rate limiting: Sleep between 1 to 3 seconds
            time.sleep(random.uniform(1.0, 3.0))

    print()
    print("=" * 60)
    print(f"Total Articles in Database : {db.total_articles()}")
    print("=" * 60)
    db.close()

if __name__ == "__main__":
    main()