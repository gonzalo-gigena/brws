from brws.endpoints.types_ import LeaguesTables
from brws.library.endpoint import Endpoint


class Coaches(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        self._endpoint = f'leagues/{league}_{season_end_year}_coaches.html'
        self._table = LeaguesTables.COACHES
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
