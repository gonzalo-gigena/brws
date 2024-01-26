from brws.endpoints.types_ import LeaguesTables
from brws.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, output=None, load=False, rewrite=False):
        self._endpoint = 'leagues'
        super().__init__(output, table=LeaguesTables.INDEX)

        self.get_request(load, rewrite)


index = Index()
print(index.get_table())
