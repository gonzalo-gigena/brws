from brws.endpoints.League.Rows import CoachesRow
from brws.endpoints.League.Tables import LeaguesTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseSingleTable


class CoachesResponse(RawHtmlResponseSingleTable):
  rowClass = CoachesRow


class Coaches(Endpoint):
  def __init__(self, league: Leagues, season_end_year: int = SEASON_END_YEAR, **kwargs):
    self._check_league(league, season_end_year)

    super().__init__(
        f'leagues/{league}_{season_end_year}_coaches.html',
        kwargs.get('output', self._calling_directory()),
        response=CoachesResponse,
        table=f'{league}_{LeaguesTables.COACHES}',
    )

    self.get_request(**kwargs)
