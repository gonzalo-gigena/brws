from brs.endpoints.types_ import PlayersTable
from brs.library.errors import InvalidTableName
from brs.library.http import HTTP


class Player(HTTP):
    def __init__(self, player_reference, tables=None):
        if tables is None:
            tables = []
        for table in tables:
            if table not in PlayersTable:
                raise InvalidTableName(table)

        self._endpoint = 'players/a/{player_reference}.html'.format(
            player_reference=player_reference,
        )

        self.get_request(tables)

    def get_request(self, tables):
        self.send_request()
        if not tables:
            self.__load_response()
        else:
            self.__load_partial_response(tables)

    def __load_response(self):
        self._data = self._response.load_tables(PlayersTable)

    def __load_partial_response(self, tables):
        self._data = self._response.load_tables(tables)

    def get_tables(self):
        return self._data.keys()

    def get_table(self, table_id):
        if table_id not in PlayersTable and table_id not in self._data.keys():
            raise InvalidTableName(table_id)
        return self._data[table_id.name]


Kareem = Player('abdulka01', [PlayersTable.SALARY])
Giannis = Player('antetgi01', [PlayersTable.SALARY])

print(Kareem.get_table(PlayersTable.SALARY))
print(Giannis.get_table(PlayersTable.SALARY))
