from brws.endpoints.types_ import StandingsTables
from brws.library.endpoint import Endpoint


class Standings(Endpoint):
    def __init__(self, league, season_end_year, tables=None, load=False, rewrite=False):
        self._check_league(league, season_end_year)
        self._check_tables(tables, StandingsTables)        
        
        endpoint = 'leagues/{league}_{season_end_year}_standings.html'.format(
            league=league,
            season_end_year=season_end_year,
        )
        super().__init__(endpoint, tables=tables or StandingsTables)

        self.get_request(load, rewrite)


standings = Standings(1950)
for table in StandingsTables:
    try:
        print(standings.get_table(StandingsTables.EXPANDED_STANDINGS))
    except Exception as e:
        print(e)