from brws.endpoints.League.Tables import LeaguesTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseSingleTable
from brws.library.Row import ScheduleRow


class ScheduleByMonthResponse(RawHtmlResponseSingleTable):
  rowClass = ScheduleRow

  def get_months(self):
    months = self._find_elements("//div[@class='filter']//a/text()")
    return ['-'.join(month.lower().split(' ')) for month in months]


class ScheduleByMonth(Endpoint):
  __months = []

  def __init__(self, league: Leagues, season_end_year: int = SEASON_END_YEAR, month: str | None = None, **kwargs):
    self._check_league(league, season_end_year)

    month_suffix = f'-{month}' if month else ''
    super().__init__(
        f'leagues/{league}_{season_end_year}_games{month_suffix}.html',
        kwargs.get('output', self._calling_directory()),
        response=ScheduleByMonthResponse,
        table=LeaguesTables.SCHEDULE,
    )

    self.get_request(**kwargs)
    self.__months = self._response.get_months()

  def get_months(self):
    return self.__months
