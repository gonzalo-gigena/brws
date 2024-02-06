from brws.endpoints.types_ import LeaguesTables
from brws.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, **kwargs):
        self._endpoint = 'leagues'
        self._table = LeaguesTables.INDEX
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
