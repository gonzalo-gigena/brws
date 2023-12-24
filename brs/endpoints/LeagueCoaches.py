from brs.endpoints._types import LeaguesTables
from brs.library.http import HTTP


class LeagueCoaches(HTTP):

    def __init__(self, season_end_year, headers=None, timeout=10):
        self._endpoint = 'leagues/NBA_{season_end_year}_coaches.html'.format(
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
        self._data = self._response.load_response(LeaguesTables.COACHES)

    def get_table(self):
        return self._data


leagueCoaches = LeagueCoaches(2024)
print(leagueCoaches.get_table())
