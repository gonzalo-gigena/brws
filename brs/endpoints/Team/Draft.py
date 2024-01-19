from brs.endpoints.types_ import Team, TeamDraftTable
from brs.library.endpoint import Endpoint


class Draft(Endpoint):
    def __init__(self, team):
        self._check_team(team)

        self._endpoint = 'teams/{team}/draft.html'.format(
            team=team,
        )

        self._table = TeamDraftTable.DRAFT
        self.get_request()


MilDraft = Draft(Team.MILWAUKEE_BUCKS)

print(MilDraft.get_table())
