from abc import ABC, abstractmethod


class SearchStrategy(ABC):
    @abstractmethod
    def matches(self, elevator, query):
        pass


class AddressSearch(SearchStrategy):
    def matches(self, elevator, query):
        return query in elevator.address.casefold()


class NumberSearch(SearchStrategy):
    def matches(self, elevator, query):
        return query == str(elevator.id)


class CombinedSearch(SearchStrategy):
    def matches(self, elevator, query):
        return AddressSearch().matches(elevator, query) or NumberSearch().matches(elevator, query)
