from brs.endpoints.types_ import PlayersTable
from brs.library.endpoint import Endpoint


class Player(Endpoint):
    def __init__(self, player_reference, tables=None):
        self._check_tables(tables, PlayersTable)

        self._endpoint = 'players/a/{player_reference}.html'.format(
            player_reference=player_reference,
        )
        if tables is not None:
            self._tables = tables
        else:
            self._tables = PlayersTable
        self.get_request()


Kareem = Player('abdulka01', [PlayersTable.SALARY])
Giannis = Player('antetgi01', [PlayersTable.SALARY])

print(Kareem.get_table(PlayersTable.SALARY))
print(Giannis.get_table(PlayersTable.SALARY))
