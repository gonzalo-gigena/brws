from brws.endpoints.types_ import TeamH2HTable
from brws.library.endpoint import Endpoint


class H2H(Endpoint):
    def __init__(self, team, **kwargs):
        self._check_team(team)

        self._endpoint = f'teams/{team}/head2head.html'
        self._table = TeamH2HTable.HEAD_2_HEAD
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__(
            f'teams/{team}/head2head.html',
            kwargs.get('output', self._calling_directory()),
            table = TeamH2HTable.HEAD_2_HEAD
        )

        self.get_request(**kwargs)
