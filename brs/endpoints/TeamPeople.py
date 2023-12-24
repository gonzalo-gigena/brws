from brs.endpoints._types import Team, TeamPeopleTables
from brs.library.constants import PEOPLE_TABLE_ID_TO_URL
from brs.library.errors import InvalidTeamAbbreviation, InvalidTableName
from brs.library.http import HTTP


class TeamPeople(HTTP):
    __table_id = None

    def __init__(self, team, table_id, headers=None, timeout=10):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)
        if table_id not in TeamPeopleTables:
            raise InvalidTableName(table_id)
        self.__table_id = table_id

        table_url = PEOPLE_TABLE_ID_TO_URL[table_id.value]
        self._endpoint = 'teams/{team}/{table_url}.html'.format(
            team=team,
            table_url=table_url,
        )

        if headers is not None:
            self._headers = headers
        self._timeout = timeout

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_response(self.__table_id)

    def get_table(self):
        return self._data


MilYByY = TeamPeople(Team.MILWAUKEE_BUCKS, TeamPeopleTables.EXECUTIVES)

print(MilYByY.get_table())
