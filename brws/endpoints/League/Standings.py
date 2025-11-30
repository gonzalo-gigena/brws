from typing import List

from brws.endpoints.League.Rows import (
  EasternConferenceRow,
  EasternDivisionRow,
  ExpandedStandingsRow,
  TeamvsTeamRow,
  WestConferenceRow,
  WestDivisionRow,
)
from brws.endpoints.League.Tables import StandingsTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseMultiTable


class StandingsResponse(RawHtmlResponseMultiTable):
  rowClasses = {
      StandingsTables.EASTERN_CONFERENCE: EasternConferenceRow,
      StandingsTables.WESTERN_CONFERENCE: WestConferenceRow,
      StandingsTables.EXPANDED_STANDINGS: ExpandedStandingsRow,
      StandingsTables.EASTERN_DIVISION: EasternDivisionRow,
      StandingsTables.WESTERN_DIVISION: WestDivisionRow,
      StandingsTables.TEAM_VS_TEAM: TeamvsTeamRow,
  }


class Standings(Endpoint):
  def __init__(
          self,
          league: Leagues,
          season_end_year: int = SEASON_END_YEAR,
          tables: List[StandingsTables] | None = None,
          **kwargs):
    self._check_league(league, season_end_year)
    self._check_tables(tables, StandingsTables)

    super().__init__(
        f'leagues/{league}_{season_end_year}_standings.html',
        kwargs.get('output', self._calling_directory()),
        tables=tables or StandingsTables,
        response=StandingsResponse
    )

    self.get_request(**kwargs)
