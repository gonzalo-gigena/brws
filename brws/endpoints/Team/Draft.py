from brws.endpoints.types_ import TeamDraftTable
from brws.library.endpoint import Endpoint


class Draft(Endpoint):
    def __init__(self, team, **kwargs):
        self._check_team(team)

        super().__init__(
            f'teams/{team}/draft.html',
            kwargs.get('output', self._calling_directory()),
            table = TeamDraftTable.DRAFT
        )

        self.get_request(**kwargs)
