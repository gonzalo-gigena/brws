from brws.endpoints.Team.tables import TeamTables
from brws.library.endpoint import Endpoint


class H2H(Endpoint):
    def __init__(self, team, **kwargs):
        self._check_team(team)

        super().__init__(
            f'teams/{team}/head2head.html',
            kwargs.get('output', self._calling_directory()),
            table = TeamTables.HEAD_2_HEAD
        )

        self.get_request(**kwargs)
