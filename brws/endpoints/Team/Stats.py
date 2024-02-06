from brws.endpoints.types_ import Team, TeamTables
from brws.library.endpoint import Endpoint


class Stats(Endpoint):

    def __init__(self, team, season_end_year, **kwargs):
        tables = kwargs.get('tables', TeamTables)
        self._check_team(team)
        self._check_tables(tables, TeamTables)

        self._endpoint = f'teams/{team}/{season_end_year}.html'
        self._tables = tables
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
