from brs.endpoints.types_ import LeaguesTables
from brs.library.response import Response
from brs.library.endpoint import Endpoint

class ScheduleByMonthResponse(Response):
    def get_months(self):
        month_elements = self._find_element('div', attrs={'class': 'filter'}).find_all('a')
        months = ['-'.join(element.get_text(strip=True).lower().split(' ')) for element in month_elements]
        return months


class ScheduleByMonth(Endpoint):
    __months = []

    def __init__(self, league, season_end_year, month=None):
        
        self._check_league(league, season_end_year)
        self._response = ScheduleByMonthResponse

        month_suffix = '-{month}'.format(month=month) if month else ''
        self._endpoint = 'leagues/{league}_{season_end_year}_games{month_suffix}.html'.format(
            league=league,
            season_end_year=season_end_year,
            month_suffix=month_suffix
        )
        
        self._table = LeaguesTables.SCHEDULE
        self._extract_links = 'body'
        self.get_request()
        self.__months = self._response.get_months()

    def get_months(self):
        return self.__months
