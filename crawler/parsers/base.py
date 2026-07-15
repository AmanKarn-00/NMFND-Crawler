from abc import ABC, abstractmethod


class BaseParser(ABC):

    @abstractmethod
    def parse(self, url):
        """
        Returns standardized article dictionary
        """
        pass