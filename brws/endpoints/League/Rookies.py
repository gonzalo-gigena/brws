from brws.endpoints.League.Rows import RookiesRow
from brws.endpoints.League.Tables import RookiesTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseSingleTable

ROOKIES_TABLE_ID_TO_URL = {
    RookiesTables.CAREER: 'rookies-career-stats',
    RookiesTables.ROOKIE_SEASON: 'rookies-season-stats',
}


class RookiesResponse(RawHtmlResponseSingleTable):
  rowClass = RookiesRow


class Rookies(Endpoint):
  def __init__(self, league: Leagues, table_id: RookiesTables, season_end_year: int = SEASON_END_YEAR, **kwargs):
    self._check_league(league, season_end_year)
    self._check_table(table_id, RookiesTables)

    table_url = ROOKIES_TABLE_ID_TO_URL[table_id.value]
    super().__init__(
        f'leagues/{league}_{season_end_year}_{table_url}.html',
        kwargs.get('output', self._calling_directory()),
        table=table_id,
        response=RookiesResponse,
    )

    self.get_request(**kwargs)
