"""
============================================================
NMFND Database Module
Author : Sandesh Kunwar
Description:
    SQLite database manager for the NMFND Dataset Builder.
============================================================
"""

import sqlite3
from pathlib import Path
from datetime import datetime


class Database:

    def __init__(self, db_path="data/news.db"):

        self.db_path = Path(db_path)

        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self.conn = sqlite3.connect(self.db_path, timeout=30)
        
        try:
            self.conn.execute("PRAGMA journal_mode=WAL;")
        except sqlite3.OperationalError:
            print("[WARNING] Could not enable WAL mode. Close any database viewers if you get lock errors.")

        self.conn.row_factory = sqlite3.Row

        self.cursor = self.conn.cursor()

        self.create_tables()

    # ------------------------------------------------------
    # Create Tables
    # ------------------------------------------------------

    def create_tables(self):

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS news(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            source TEXT,

            url TEXT UNIQUE,

            title TEXT,

            article TEXT,

            image_name TEXT,

            image_url TEXT,

            publish_date TEXT,

            category TEXT,

            label TEXT,

            collected_at TEXT

        )

        """)

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS crawler_log(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            source TEXT,

            url TEXT,

            status TEXT,

            message TEXT,

            timestamp TEXT

        )

        """)

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS images(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            news_id INTEGER,

            filename TEXT,

            filepath TEXT,

            downloaded INTEGER,

            FOREIGN KEY(news_id)

            REFERENCES news(id)

        )

        """)
        self.cursor.execute("""
CREATE TABLE IF NOT EXISTS url_queue(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    source TEXT,

    url TEXT UNIQUE,

    discovered_at TEXT,

    visited INTEGER DEFAULT 0,

    error TEXT

)
""")

        self.conn.commit()

    # ------------------------------------------------------
    # Insert News
    # ------------------------------------------------------

    def insert_news(

        self,

        source,

        url,

        title,

        article,

        image_name,

        image_url,

        publish_date,

        category,

        label

    ):

        try:

            self.cursor.execute("""

            INSERT INTO news(

                source,

                url,

                title,

                article,

                image_name,

                image_url,

                publish_date,

                category,

                label,

                collected_at

            )

            VALUES(?,?,?,?,?,?,?,?,?,?)

            """,

            (

                source,

                url,

                title,

                article,

                image_name,

                image_url,

                publish_date,

                category,

                label,

                datetime.now().isoformat()

            ))

            self.conn.commit()

            return True

        except sqlite3.IntegrityError:

            return False

    # ------------------------------------------------------
    # Insert Image
    # ------------------------------------------------------

    def insert_image(

        self,

        news_id,

        filename,

        filepath,

        downloaded

    ):

        self.cursor.execute("""

        INSERT INTO images(

            news_id,

            filename,

            filepath,

            downloaded

        )

        VALUES(?,?,?,?)

        """,

        (

            news_id,

            filename,

            filepath,

            downloaded

        ))

        self.conn.commit()

    # ------------------------------------------------------
    def article_exists(self, url):

        self.cursor.execute(

            "SELECT id FROM news WHERE url=?",

            (url,)

        )

        return self.cursor.fetchone() is not None

    # ------------------------------------------------------
    # Queue Management
    # ------------------------------------------------------

    def enqueue_url(self, source, url):
        try:
            self.cursor.execute("""
            INSERT INTO url_queue(source, url, discovered_at, visited)
            VALUES(?,?,?,0)
            """, (source, url, datetime.now().isoformat()))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get_unvisited_urls(self, limit=50):
        self.cursor.execute(
            "SELECT id, source, url FROM url_queue WHERE visited=0 LIMIT ?",
            (limit,)
        )
        return self.cursor.fetchall()

    def mark_url_visited(self, queue_id, error=None):
        self.cursor.execute(
            "UPDATE url_queue SET visited=1, error=? WHERE id=?",
            (error, queue_id)
        )
        self.conn.commit()

    # ------------------------------------------------------
    # Get Article Count
    # ------------------------------------------------------

    def total_articles(self):

        self.cursor.execute(

            "SELECT COUNT(*) FROM news"

        )

        return self.cursor.fetchone()[0]

    # ------------------------------------------------------
    # Log Crawler
    # ------------------------------------------------------

    def log(

        self,

        source,

        url,

        status,

        message

    ):

        self.cursor.execute("""

        INSERT INTO crawler_log(

            source,

            url,

            status,

            message,

            timestamp

        )

        VALUES(?,?,?,?,?)

        """,

        (

            source,

            url,

            status,

            message,

            datetime.now().isoformat()

        ))

        self.conn.commit()

    # ------------------------------------------------------
    # Close
    # ------------------------------------------------------

    def close(self):

        self.conn.close()


if __name__ == "__main__":

    db = Database()

    print("Database Created Successfully")

    print("Articles :", db.total_articles())

    db.close()