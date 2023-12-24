from brs.endpoints._types import Team
from brs.library.errors import InvalidTeamAbbreviation
from brs.library.http import HTTP


class TeamIndex(HTTP):
    __team = None

    def __init__(self, team):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)

        self.__team = team
        self._endpoint = 'teams/{team}'.format(
            team=team,
        )

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_table(self.__team)

    def get_table(self):
        return self._data


MilIndex = TeamIndex(Team.MILWAUKEE_BUCKS)

print(MilIndex.get_table())
