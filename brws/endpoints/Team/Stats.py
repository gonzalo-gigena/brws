from typing import List

from brws.endpoints.Team.Tables import StatsTables
from brws.endpoints.types_ import Team
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseMultiTable


class StatsResponse(RawHtmlResponseMultiTable):
  # TODO complete
  rowClasses = {}


class Stats(Endpoint):
  def __init__(
          self,
          team: Team,
          season_end_year: int = SEASON_END_YEAR,
          tables: List[StatsTables] | None = None,
          **kwargs):
    self._check_team(team)
    self._check_tables(tables, StatsTables)

    super().__init__(
        f'teams/{team}/{season_end_year}.html',
        kwargs.get('output', self._calling_directory()),
        tables=tables or StatsTables,
        response=StatsResponse
    )

    self.get_request(**kwargs)
