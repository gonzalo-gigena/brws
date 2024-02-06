from brws.endpoints.types_ import Team, TeamPeopleTables
from brws.library.constants import PEOPLE_TABLE_ID_TO_URL
from brws.library.endpoint import Endpoint


class People(Endpoint):

    def __init__(self, team, table_id, **kwargs):
        self._check_team(team)
        self._check_table(table_id, TeamPeopleTables)

        table_url = PEOPLE_TABLE_ID_TO_URL[table_id.value]
        self._endpoint = f'teams/{team}/{table_url}.html'
        self._table = table_id
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)

        self.get_request(load, save, rewrite)
