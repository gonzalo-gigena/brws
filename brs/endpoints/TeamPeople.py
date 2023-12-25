from brs.endpoints.types_ import Team, TeamPeopleTables
from brs.library.constants import PEOPLE_TABLE_ID_TO_URL
from brs.library.errors import InvalidTeamAbbreviation, InvalidTableName
from brs.library.http import HTTP


class TeamPeople(HTTP):
    __table_id = None

    def __init__(self, team, table_id):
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

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_table(self.__table_id)

    def get_table(self):
        return self._data


for table in TeamPeopleTables:
    MilYByY = TeamPeople(Team.MILWAUKEE_BUCKS, table)
    print(MilYByY.get_table())
