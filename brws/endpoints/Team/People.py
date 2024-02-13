from brws.endpoints.types_ import TeamPeopleTables
from brws.library.constants import PEOPLE_TABLE_ID_TO_URL
from brws.library.endpoint import Endpoint


class People(Endpoint):

    def __init__(self, team, table_id, **kwargs):
        self._check_team(team)
        self._check_table(table_id, TeamPeopleTables)

        table_url = PEOPLE_TABLE_ID_TO_URL[table_id.value]
        super().__init__(
            f'teams/{team}/{table_url}.html',
            kwargs.get('output', self._calling_directory()),
            table = table_id
        )

        self.get_request(**kwargs)
