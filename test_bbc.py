from crawler.parser_factory import ParserFactory

factory = ParserFactory()

parser = factory.get_parser(
    "https://www.bbc.com/nepali/articles/cx2j015zj2po"
)

news = parser.parse(
    "https://www.bbc.com/nepali/articles/cx2j015zj2po"
)

print(news["title"])