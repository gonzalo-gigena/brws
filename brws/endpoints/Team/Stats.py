from brws.endpoints.Team.Tables import StatsTables
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseMultiTable


class StatsResponse(RawHtmlResponseMultiTable):
  # TODO complete
  rowClasses = {}


class Stats(Endpoint):
  def __init__(self, team, season_end_year, tables=None, **kwargs):
    self._check_team(team)
    self._check_tables(tables, StatsTables)

    super().__init__(
        f'teams/{team}/{season_end_year}.html',
        kwargs.get('output', self._calling_directory()),
        tables=tables or StatsTables,
        response=StatsResponse
    )

    self.get_request(**kwargs)
