from brs.endpoints.types_ import StandingsTables
from brs.library.endpoint import Endpoint


class Standings(Endpoint):
    def __init__(self, league, season_end_year, tables=None):
        self._check_league(league, season_end_year)
        self._check_tables(tables, StandingsTables)        
        
        
        self._endpoint = 'leagues/{league}_{season_end_year}_standings.html'.format(
            season_end_year=season_end_year,
        )
        
        if tables is not None:
            self._tables = tables
        else:
            self._tables = StandingsTables
        self.get_request(tables)


standings = Standings(1950)
for table in StandingsTables:
    try:
        print(standings.get_table(StandingsTables.EXPANDED_STANDINGS))
    except Exception as e:
        print(e)