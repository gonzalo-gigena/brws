from brws.endpoints.types_ import PlayersTable
from brws.library.endpoint import Endpoint


class Player(Endpoint):
    def __init__(self, player_reference, tables=None, load=False, rewrite=False):
        self._check_tables(tables, PlayersTable)

        endpoint = 'players/a/{player_reference}.html'.format(
            player_reference=player_reference,
        )
        super().__init__(endpoint, tabls=tables or PlayersTable)

        self.get_request(load, rewrite)


Kareem = Player('abdulka01', [PlayersTable.SALARY])
Giannis = Player('antetgi01', [PlayersTable.SALARY])

print(Kareem.get_table(PlayersTable.SALARY))
print(Giannis.get_table(PlayersTable.SALARY))
