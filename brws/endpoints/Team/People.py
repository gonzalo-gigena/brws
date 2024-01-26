from brws.endpoints.types_ import Team, TeamPeopleTables
from brws.library.constants import PEOPLE_TABLE_ID_TO_URL
from brws.library.endpoint import Endpoint


class People(Endpoint):

    def __init__(self, team, table_id, output=None, source=None, load=False, rewrite=False):
        self._check_team(team)
        self._check_table(table_id, TeamPeopleTables)

        table_url = PEOPLE_TABLE_ID_TO_URL[table_id.value]
        self._endpoint = f'teams/{team}/{table_url}.html'
        super().__init__(output)

        self._table = table_id
        self.get_request(load, rewrite)

for table in TeamPeopleTables:
    MilYByY = People(Team.MILWAUKEE_BUCKS, table)
    print(MilYByY.get_table())
