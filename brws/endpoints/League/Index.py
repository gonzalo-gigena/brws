from brws.endpoints.types_ import LeaguesTables
from brws.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, **kwargs):
        self._endpoint = 'leagues'
        self._table = LeaguesTables.INDEX
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
