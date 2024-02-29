from brws.endpoints.League.tables import StandingsTables
from brws.library.endpoint import Endpoint


class Standings(Endpoint):
    def __init__(self, league, season_end_year, tables=None, **kwargs):
        self._check_league(league, season_end_year)
        self._check_tables(tables, StandingsTables)

        super().__init__(
            f'leagues/{league}_{season_end_year}_standings.html',
            kwargs.get('output', self._calling_directory()),
            tables = tables or StandingsTables
        )

        self.get_request(**kwargs)
