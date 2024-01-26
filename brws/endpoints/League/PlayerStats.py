from brws.endpoints.types_ import PlayerStatsTables
from brws.library.constants import PLAYER_STATS_TABLE_ID_TO_URL
from brws.library.endpoint import Endpoint


class PlayerStats(Endpoint):

    def __init__(self, league, season_end_year, table_id, load=False, rewrite=False):
        self._check_league(league, season_end_year)
        self._check_table(table_id, PlayerStatsTables)

        table_url = PLAYER_STATS_TABLE_ID_TO_URL[table_id.value]
        endpoint = 'leagues/{league}_{season_end_year}_{table_url}.html'.format(
            league=league,
            season_end_year=season_end_year,
            table_url=table_url,
        )
        super().__init__(endpoint, table=table_id)

        self.get_request(load, rewrite)


for table in PlayerStatsTables:
    playerStats = PlayerStats(2024, table)
    print(playerStats.get_table())
