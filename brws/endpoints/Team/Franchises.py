from brws.endpoints.Team.Tables import TeamFranchisesTables
from brws.library.endpoint import Endpoint


class Franchises(Endpoint):

    def __init__(self, **kwargs):

        super().__init__(
            f'teams',
            kwargs.get('output', self._calling_directory()),
            tables = TeamFranchisesTables
        )

        self.get_request(**kwargs)
