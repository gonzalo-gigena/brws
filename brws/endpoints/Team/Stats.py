from brws.endpoints.types_ import Team, TeamTables
from brws.library.endpoint import Endpoint


class Stats(Endpoint):

    def __init__(self, team, season_end_year, tables=None):
        self._check_team(team)
        self._check_tables(tables, TeamTables)

        self._endpoint = 'teams/{team}/{season_end_year}.html'.format(
            team=team,
            season_end_year=season_end_year
        )

        if tables is not None:
            self._tables = tables
        else:
            self._tables = TeamTables
        self.get_request()


lakers = Stats(Team.LOS_ANGELES_LAKERS, 2023)
for table in TeamTables:
    try:
        print(lakers.get_table(table))
    except:
        pass