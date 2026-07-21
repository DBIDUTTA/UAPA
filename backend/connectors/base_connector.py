from abc import ABC, abstractmethod


class BaseConnector(ABC):

    @abstractmethod
    def search(self, query: str):
        """
        Execute a search.

        Returns standardized results.
        """
        pass