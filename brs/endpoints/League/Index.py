from brs.endpoints.types_ import LeaguesTables
from brs.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, load=False, rewrite=False):
        super().__init__('leagues', table=LeaguesTables.INDEX)

        self.get_request(load, rewrite)


index = Index()
print(index.get_table())
