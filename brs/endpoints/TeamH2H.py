from brs.endpoints._types import Team, TeamH2HTable
from brs.library.errors import InvalidTeamAbbreviation
from brs.library.http import HTTP


class TeamH2H(HTTP):
    def __init__(self, team, headers=None, timeout=10):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)

        self._endpoint = 'teams/{team}/head2head.html'.format(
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
        self._data = self._response.load_response(TeamH2HTable.HEAD_2_HEAD)

    def get_table(self):
        return self._data


MilH2H = TeamH2H(Team.MILWAUKEE_BUCKS)

print(MilH2H.get_table())
