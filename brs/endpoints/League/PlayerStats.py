from brs.endpoints.types_ import PlayerStatsTables
from brs.library.constants import PLAYER_STATS_TABLE_ID_TO_URL
from brs.library.endpoint import Endpoint


class PlayerStats(Endpoint):

    def __init__(self, league, season_end_year, table_id):
        self._check_league(league, season_end_year)
        self._check_table(table_id, PlayerStatsTables)

        table_url = PLAYER_STATS_TABLE_ID_TO_URL[table_id.value]
        self._endpoint = 'leagues/{league}_{season_end_year}_{table_url}.html'.format(
            season_end_year=season_end_year,
            table_url=table_url,
        )

        self._table = table_id
        self.get_request()


for table in PlayerStatsTables:
    playerStats = PlayerStats(2024, table)
    print(playerStats.get_table())
