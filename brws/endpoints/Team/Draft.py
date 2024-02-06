from brws.endpoints.types_ import Team, TeamDraftTable
from brws.library.endpoint import Endpoint


class Draft(Endpoint):
    def __init__(self, team, **kwargs):
        self._check_team(team)

        self._endpoint = f'teams/{team}/draft.html'
        self._table = TeamDraftTable.DRAFT
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)

