import pandas as pd

from brws.endpoints.Playoffs.Tables import PlayoffsTables
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseSingleTable
from brws.library.Row import ScheduleRow


class ScheduleResponse(RawHtmlResponseSingleTable):
  rowClass = ScheduleRow


class Schedule(Endpoint):
  def __init__(self, league, season_end_year, **kwargs):
    self._check_league(league, season_end_year)

    super().__init__(
        f'playoffs/{league}_{season_end_year}_games.html',
        kwargs.get('output', self._calling_directory()),
        response=ScheduleResponse,
        table=PlayoffsTables.SCHEDULE,
    )

    self.get_request(**kwargs)
