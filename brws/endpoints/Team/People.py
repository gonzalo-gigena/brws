from brws.endpoints.types_ import Team, TeamPeopleTables
from brws.library.constants import PEOPLE_TABLE_ID_TO_URL
from brws.library.endpoint import Endpoint


class People(Endpoint):
    __table_id = None

    def __init__(self, team, table_id):
        self._check_team(team)
        self._check_table(table_id, TeamPeopleTables)

        table_url = PEOPLE_TABLE_ID_TO_URL[table_id.value]
        self._endpoint = 'teams/{team}/{table_url}.html'.format(
            team=team,
            table_url=table_url,
        )

        self._table = table_id
        self.get_request()

for table in TeamPeopleTables:
    MilYByY = People(Team.MILWAUKEE_BUCKS, table)
    print(MilYByY.get_table())
