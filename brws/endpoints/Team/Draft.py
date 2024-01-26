from brws.endpoints.types_ import Team, TeamDraftTable
from brws.library.endpoint import Endpoint


class Draft(Endpoint):
    def __init__(self, team, output=None, source=None, load=False, rewrite=False):
        self._check_team(team)

        self._endpoint = f'teams/{team}/draft.html'
        super().__init__(output)
        
        self._table = TeamDraftTable.DRAFT
        self.get_request(load, rewrite)


MilDraft = Draft(Team.MILWAUKEE_BUCKS)

print(MilDraft.get_table())
