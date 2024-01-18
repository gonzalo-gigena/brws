from brs.endpoints.types_ import LeaguesTables
from brs.library.http import Endpoint
from brs.library.utils import get_leagues


class Coaches(Endpoint):

    def __init__(self, league, season_end_year):
        self._check_league(league, season_end_year)

        self._endpoint = 'leagues/{league}_{season_end_year}_coaches.html'.format(
            season_end_year=season_end_year,
        )
        
        self._table = LeaguesTables.COACHES
        self.get_request()


leagueCoaches = Coaches(2024)
print(leagueCoaches.get_table())
