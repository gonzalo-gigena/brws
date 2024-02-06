from brws.endpoints.types_ import LeaguesTables
from brws.library.endpoint import Endpoint


class Coaches(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        self._endpoint = f'leagues/{league}_{season_end_year}_coaches.html'
        self._table = LeaguesTables.COACHES
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
