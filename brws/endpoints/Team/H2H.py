from brws.endpoints.types_ import Team, TeamH2HTable
from brws.library.endpoint import Endpoint


class H2H(Endpoint):
    def __init__(self, team):
        self._check_team(team)

        self._endpoint = 'teams/{team}/head2head.html'.format(
            team=team,
        )

        self._table = TeamH2HTable.HEAD_2_HEAD
        self.get_request()


MilH2H = H2H(Team.MILWAUKEE_BUCKS)

print(MilH2H.get_table())
