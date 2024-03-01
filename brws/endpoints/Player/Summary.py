from brws.endpoints.Player.tables import PlayersTable
from brws.library.endpoint import Endpoint


class Summary(Endpoint):
    def __init__(self, player_reference, **kwargs):
        tables = kwargs.get('tables', PlayersTable)
        self._check_tables(tables, PlayersTable)

        super().__init__(
            f'players/b/{player_reference}.html',
            kwargs.get('output', self._calling_directory()),
            tables = tables
        )

        self.get_request(**kwargs)
