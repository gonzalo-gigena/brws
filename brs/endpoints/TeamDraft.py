from brs.endpoints._types import Team, TeamDraftTable
from brs.library.errors import InvalidTeamAbbreviation
from brs.library.http import HTTP


class TeamDraft(HTTP):
    def __init__(self, team, headers=None, timeout=10):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)

        self._endpoint = 'teams/{team}/draft.html'.format(
            team=team,
        )

        if headers is not None:
            self._headers = headers
        self._timeout = timeout

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_response(TeamDraftTable.DRAFT)

    def get_table(self):
        return self._data


MilDraft = TeamDraft(Team.MILWAUKEE_BUCKS)

print(MilDraft.get_table())
