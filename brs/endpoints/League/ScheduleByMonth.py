from brs.endpoints.types_ import LeaguesTables, Leagues
from brs.library.errors import InvalidLeague
from brs.library.http import HTTP, Response


class ScheduleByMonthResponse(Response):
    def get_months(self):
        month_elements = self._find_element('div', attrs={'class': 'filter'}).find_all('a')
        months = ['-'.join(element.get_text(strip=True).lower().split(' ')) for element in month_elements]
        return months


class ScheduleByMonth(HTTP):
    _response = ScheduleByMonthResponse
    __months = []

    def __init__(self, league, season_end_year, month=None):
        #        if month and month not in Months:
        #            raise InvalidMonth(month)
        if league not in Leagues:
            raise InvalidLeague(league)

        month_suffix = '-{month}'.format(month=month) if month else ''
        self._endpoint = 'leagues/{league}_{season_end_year}_games{month_suffix}.html'.format(
            league=league,
            season_end_year=season_end_year,
            month_suffix=month_suffix
        )
        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_table(table_id=LeaguesTables.SCHEDULE, extract_links='body')
        self.__months = self._response.get_months()

    def get_table(self):
        return self._data

    def get_months(self):
        return self.__months

# schedule = ScheduleByMonth(Leagues.NATIONAL_BASKETBALL_ASSOCIATION, 2024)
# print(schedule.get_months())
