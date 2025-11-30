from brws.endpoints.Playoffs.Tables import PlayoffsTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseSingleTable
from brws.library.Row import ScheduleRow


class ScheduleResponse(RawHtmlResponseSingleTable):
  rowClass = ScheduleRow


class Schedule(Endpoint):
  def __init__(self, league: Leagues, season_end_year: int = SEASON_END_YEAR, **kwargs):
    self._check_league(league, season_end_year)

    super().__init__(
        f'playoffs/{league}_{season_end_year}_games.html',
        kwargs.get('output', self._calling_directory()),
        response=ScheduleResponse,
        table=PlayoffsTables.SCHEDULE,
    )

    self.get_request(**kwargs)
