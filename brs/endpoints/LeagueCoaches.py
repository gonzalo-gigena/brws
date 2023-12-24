from brs.endpoints._types import LeaguesTables
from brs.library.http import HTTP, Response


class LeagueCoachesResponse(Response):
    def load_response(self):
        df_table = self._find_table(LeaguesTables.COACHES)
        return df_table


class LeagueCoaches(HTTP):

    def __init__(self, season_end_year, table_id, headers=None, timeout=10):
        self._response = LeagueCoachesResponse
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
        self._data = self._response.load_response()

    def get_table(self):
        return self._data


schedule = LeagueCoaches(2024)
print(schedule.get_table())
