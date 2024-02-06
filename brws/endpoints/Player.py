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

        self.get_request(**kwargs)
