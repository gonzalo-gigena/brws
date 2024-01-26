from brws.endpoints.types_ import Team, TeamTables
from brws.library.endpoint import Endpoint


class Stats(Endpoint):

    def __init__(self, team, season_end_year, tables=None, output=None, source=None, load=False, rewrite=False):
        self._check_team(team)
        self._check_tables(tables, TeamTables)

        self._endpoint = f'teams/{team}/{season_end_year}.html'
        super().__init__(output)

        self._tables = tables or TeamTables
        self.get_request(load, rewrite)


lakers = Stats(Team.LOS_ANGELES_LAKERS, 2023)
for table in TeamTables:
    try:
        print(lakers.get_table(table))
    except:
        pass