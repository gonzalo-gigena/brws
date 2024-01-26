from brws.endpoints.types_ import PlayersTable
from brws.library.endpoint import Endpoint


class Player(Endpoint):
    def __init__(self, player_reference, tables=None, output=None, load=False, rewrite=False):
        self._check_tables(tables, PlayersTable)

        self._endpoint = f'players/a/{player_reference}.html'
        super().__init__(output, tables=tables or PlayersTable)

        self.get_request(load, rewrite)


Kareem = Player('abdulka01', [PlayersTable.SALARY])
Giannis = Player('antetgi01', [PlayersTable.SALARY])

print(Kareem.get_table(PlayersTable.SALARY))
print(Giannis.get_table(PlayersTable.SALARY))
