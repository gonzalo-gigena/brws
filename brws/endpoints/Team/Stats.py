from brws.endpoints.types_ import TeamTables
from brws.library.endpoint import Endpoint


class Stats(Endpoint):

    def __init__(self, team, season_end_year, **kwargs):
        tables = kwargs.get('tables', TeamTables)
        self._check_team(team)
        self._check_tables(tables, TeamTables)

        super().__init__(
            f'teams/{team}/{season_end_year}.html',
            kwargs.get('output', self._calling_directory()),
            tables = tables
        )

        self.get_request(**kwargs)
