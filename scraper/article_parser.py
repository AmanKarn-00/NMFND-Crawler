from newspaper import Article

def parse_article(url):

    article = Article(url)

    article.download()

    article.parse()

    return {

        "title": article.title,

        "text": article.text,

        "image": article.top_image,

        "authors": article.authors,

        "publish_date": article.publish_date

    }