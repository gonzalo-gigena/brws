from brws.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, team, **kwargs):
        self._check_team(team)

        self._endpoint = f'teams/{team}'
        self._table = team
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__(
            f'teams/{team}',
            kwargs.get('output', self._calling_directory()),
            team
        )

        self.get_request(**kwargs)
