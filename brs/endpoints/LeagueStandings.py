from brs.endpoints.types_ import StandingsTables
from brs.library.errors import InvalidTableName
from brs.library.http import HTTP


class LeagueStandings(HTTP):
    def __init__(self, season_end_year, tables=None):
        if tables is None:
            tables = []
        for elem in tables:
            if elem not in StandingsTables:
                raise InvalidTableName(elem)
        self._endpoint = 'leagues/NBA_{season_end_year}_standings.html'.format(
            season_end_year=season_end_year,
        )
        self.get_request(tables)

    def get_request(self, tables):
        self.send_request()
        if not tables:
            self.__load_response()
        else:
            self.__load_partial_response(tables)

    def __load_response(self):
        self._data = self._response.load_tables(StandingsTables)

    def __load_partial_response(self, tables):
        self._data = self._response.load_tables(tables)

    def get_tables(self):
        return self._data.keys()

    def get_table(self, table_id):
        if table_id not in StandingsTables and table_id not in self._data.keys():
            raise InvalidTableName(table_id)
        return self._data[table_id.name]


standings = LeagueStandings(1950)
for table in StandingsTables:
    try:
        print(standings.get_table(StandingsTables.EXPANDED_STANDINGS))
    except Exception as e:
        print(e)