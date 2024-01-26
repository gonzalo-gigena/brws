from brws.endpoints.types_ import Team
from brws.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, team, output=None, source=None, load=False, rewrite=False):
        self._check_team(team)

        self._table = team
        self._endpoint = f'teams/{team}'
        super().__init__(output)
        
        self.get_request(load, rewrite)


MilIndex = Index(Team.MILWAUKEE_BUCKS)

print(MilIndex.get_table())
