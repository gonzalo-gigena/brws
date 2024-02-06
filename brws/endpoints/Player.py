from brws.endpoints.types_ import PlayersTable
from brws.library.endpoint import Endpoint


class Player(Endpoint):
    def __init__(self, player_reference, **kwargs):
        tables = kwargs.get('tables', PlayersTable)
        self._check_tables(tables, PlayersTable)

        self._endpoint = f'players/a/{player_reference}.html'
        self._tables = tables
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
