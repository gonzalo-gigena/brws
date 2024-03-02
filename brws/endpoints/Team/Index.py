from brws.library.endpoint import Endpoint


class Index(Endpoint):

    def __init__(self, team, **kwargs):
        self._check_team(team)

        super().__init__(
            f'teams/{team}',
            kwargs.get('output', self._calling_directory()),
            table = team
        )

        self.get_request(**kwargs)
