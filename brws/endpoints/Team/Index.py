from brws.endpoints.types_ import Team
from brws.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, team):
        self._check_team(team)

        self._table = team
        self._endpoint = 'teams/{team}'.format(
            team=team,
        )

        self.get_request()


MilIndex = Index(Team.MILWAUKEE_BUCKS)

print(MilIndex.get_table())
