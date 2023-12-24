from brs.endpoints._types import StandingsTables
from brs.library.errors import InvalidTableName
from brs.library.http import HTTP, Response


class LeagueStandingsResponse(Response):
    """
    Depending on the season the game was played the amount of tables varies
    """
    def load_response(self):
        data = {}
        for table_id in StandingsTables:
            try:
                table = self._find_table(table_id)
                data[table_id.name] = table
            except:
                pass
        return data


class LeagueStandings(HTTP):
    def __init__(self, season_end_year, headers=None, timeout=10):
        self._response = LeagueStandingsResponse
        self._endpoint = 'leagues/NBA_{season_end_year}_standings.html'.format(
            season_end_year=season_end_year,
        )

        if headers is not None:
            self._headers = headers
        self._timeout = timeout

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_response()

    def get_tables(self):
        return self._data.keys()

    def get_table(self, table_id):
        if table_id not in StandingsTables and table_id not in self._data.keys():
            raise InvalidTableName(table_id)
        return self._data[table_id.name]


standings = LeagueStandings(2024)
print(standings.get_tables())
