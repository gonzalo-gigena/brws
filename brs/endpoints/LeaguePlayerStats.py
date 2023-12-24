from brs.endpoints._types import PlayerStatsTables
from brs.library.constants import PLAYER_STATS_TABLE_ID_TO_URL
from brs.library.errors import InvalidTableName
from brs.library.http import HTTP, Response


class LeaguePlayerStatsResponse(Response):
    def load_response(self, table_id):
        df_table = self._find_table(table_id)
        return df_table


class LeaguePlayerStats(HTTP):
    __table_id = None

    def __init__(self, season_end_year, table_id, headers=None, timeout=10):
        if table_id not in PlayerStatsTables:
            raise InvalidTableName(table_id)
        self._table_id = table_id
        table_url = PLAYER_STATS_TABLE_ID_TO_URL[table_id.value]
        self._response = LeaguePlayerStatsResponse
        self._endpoint = 'leagues/NBA_{season_end_year}_{table_url}.html'.format(
            season_end_year=season_end_year,
            table_url=table_url,
        )

        if headers is not None:
            self._headers = headers
        self._timeout = timeout

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_response(self.__table_id)

    def get_table(self):
        return self._data


playerStats = LeaguePlayerStats(2024, PlayerStatsTables.PER_GAME)
print(playerStats.get_table())
