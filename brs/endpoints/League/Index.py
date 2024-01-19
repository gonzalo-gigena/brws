from brs.endpoints.types_ import LeaguesTables
from brs.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self):
        self._endpoint = 'leagues'
        self._table = LeaguesTables.INDEX
        self.get_request()


index = Index()
print(index.get_table())
