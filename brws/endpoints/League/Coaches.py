from brws.endpoints.types_ import LeaguesTables
from brws.library.endpoint import Endpoint


class Coaches(Endpoint):

    def __init__(self, league, season_end_year, output=None, source=None, load=False, rewrite=False):
        self._check_league(league, season_end_year)

        self._endpoint = f'leagues/{league}_{season_end_year}_coaches.html'
        super().__init__(table=LeaguesTables.COACHES)

        self.get_request(load, rewrite)


leagueCoaches = Coaches(2024)
print(leagueCoaches.get_table())
