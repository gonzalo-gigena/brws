from brws.endpoints.types_ import StandingsTables
from brws.library.endpoint import Endpoint


class Standings(Endpoint):
    def __init__(self, league, season_end_year, tables=None, **kwargs):
        self._check_league(league, season_end_year)
        self._check_tables(tables, StandingsTables)

        self._endpoint = f'leagues/{league}_{season_end_year}_standings.html'
        self._tables = tables or StandingsTables
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
