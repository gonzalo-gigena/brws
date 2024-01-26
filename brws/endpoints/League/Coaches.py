from brws.endpoints.types_ import LeaguesTables
from brws.library.endpoint import Endpoint


class Coaches(Endpoint):

    def __init__(self, league, season_end_year, load=False, rewrite=False):
        self._check_league(league, season_end_year)

        endpoint = 'leagues/{league}_{season_end_year}_coaches.html'.format(
            league=league,
            season_end_year=season_end_year,
        )
        super().__init__(endpoint, table=LeaguesTables.COACHES)

        self.get_request(load, rewrite)


leagueCoaches = Coaches(2024)
print(leagueCoaches.get_table())
