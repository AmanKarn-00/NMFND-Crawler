from crawler.parsers.bbc import BBCParser
from crawler.parsers.onlinekhabar import OnlineKhabarParser
from crawler.parsers.setopati import SetopatiParser
from crawler.parsers.factcheck import FactCheckParser


class ParserFactory:

    def __init__(self):

        self.parsers = {

            "bbc.com": BBCParser(),
            "bbc.co.uk": BBCParser(),
            "onlinekhabar.com": OnlineKhabarParser(),
            "setopati.com": SetopatiParser(),
            "nepalfactcheck.org": FactCheckParser(),

        }

    def get_parser(self, url):

        for domain, parser in self.parsers.items():

            if domain in url:

                return parser

        raise Exception(f"No parser registered for {url}")