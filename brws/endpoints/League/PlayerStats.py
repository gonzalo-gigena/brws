from brws.endpoints.League.Tables import PlayerStatsTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseMultiTable

PLAYER_STATS_TABLE_ID_TO_URL = {
    PlayerStatsTables.TOTALS.value: 'totals',
    PlayerStatsTables.PER_GAME.value: 'per_game',
    PlayerStatsTables.PER_36_MIN.value: 'per_minute',
    PlayerStatsTables.PER_POSS.value: 'per_poss',
    PlayerStatsTables.ADVANCED.value: 'advanced',
    PlayerStatsTables.PLAY_BY_PLAY.value: 'play-by-play',
    PlayerStatsTables.SHOOTING.value: 'shooting',
    PlayerStatsTables.ADJUSTED_SHOOTING.value: 'adj_shooting',
}


class PlayerStatsReponse(RawHtmlResponseMultiTable):
  # TODO complete
  rowClasses = {}


class PlayerStats(Endpoint):
  def __init__(self, league: Leagues, table_id: PlayerStatsTables, season_end_year: int = SEASON_END_YEAR, **kwargs):
    self._check_league(league, season_end_year)
    self._check_table(table_id, PlayerStatsTables)

    table_url = PLAYER_STATS_TABLE_ID_TO_URL[table_id.value]
    super().__init__(
        f'leagues/{league}_{season_end_year}_{table_url}.html',
        kwargs.get('output', self._calling_directory()),
        table=table_id,
        response=PlayerStatsReponse,
    )

    self.get_request(**kwargs)
