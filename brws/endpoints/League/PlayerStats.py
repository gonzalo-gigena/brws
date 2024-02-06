from brws.endpoints.types_ import PlayerStatsTables
from brws.library.constants import PLAYER_STATS_TABLE_ID_TO_URL
from brws.library.endpoint import Endpoint


class PlayerStats(Endpoint):

    def __init__(self, league, season_end_year, table_id, **kwargs):
        self._check_league(league, season_end_year)
        self._check_table(table_id, PlayerStatsTables)

        table_url = PLAYER_STATS_TABLE_ID_TO_URL[table_id.value]
        self._endpoint = f'leagues/{league}_{season_end_year}_{table_url}.html'
        self._table = table_id
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
