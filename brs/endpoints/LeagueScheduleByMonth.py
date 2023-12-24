from brs.endpoints._types import LeaguesTables, Months
from brs.library.errors import InvalidMonth
from brs.library.http import HTTP, Response


class LeagueScheduleByMonthResponse(Response):
    def load_response(self):
        df_table = self._find_table(LeaguesTables.SCHEDULE)
        return df_table


class LeagueScheduleByMonth(HTTP):

    def __init__(self, season_end_year, month, headers=None, timeout=10):
        if month not in Months:
            raise InvalidMonth(month)
        self._response = LeagueScheduleByMonthResponse
        self._endpoint = 'leagues/NBA_{season_end_year}_games-{month}.html'.format(
            season_end_year=season_end_year,
            month=month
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


schedule = LeagueScheduleByMonth(2024, Months.OCTOBER)
print(schedule.get_table())
