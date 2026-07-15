import os

import pandas as pd

from rss_reader import fetch_articles

from article_parser import parse_article

from image_downloader import download_image

RSS = "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml"

articles = fetch_articles(RSS)

rows = []

os.makedirs("data/images/real",exist_ok=True)

for i,a in enumerate(articles):

    try:

        news = parse_article(a["url"])

        image_name = f"{i:06}.jpg"

        download_image(

            news["image"],

            f"data/images/real/{image_name}"

        )

        rows.append({

            "id":i,

            "title":news["title"],

            "text":news["text"],

            "image":image_name,

            "url":a["url"],

            "date":news["publish_date"],

            "label":"Real"

        })

        print(i,news["title"])

    except Exception as e:

        print(e)

df = pd.DataFrame(rows)

df.to_csv("data/metadata.csv",index=False)