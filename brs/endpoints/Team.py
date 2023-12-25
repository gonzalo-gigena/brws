from brs.endpoints.types_ import Team, TeamTables
from brs.library.constants import TEAM_CONFIG
from brs.library.errors import InvalidTeamAbbreviation, InvalidTableName
from brs.library.http import HTTP


class TeamStats(HTTP):

    def __init__(self, team, season_end_year, tables=None):
        if tables is None:
            tables = []
        if team not in Team:
            raise InvalidTeamAbbreviation(team)
        for table in tables:
            if table not in TeamTables:
                raise InvalidTableName(table)
        self._endpoint = 'teams/{team}/{season_end_year}.html'.format(
            team=team,
            season_end_year=season_end_year
        )
        self._config = TEAM_CONFIG

        self.get_request(tables)

    def get_request(self, tables):
        self.send_request()
        if not tables:
            self.__load_response()
        else:
            self.__load_partial_response(tables)

    def __load_response(self):
        self._data = self._response.load_tables(TeamTables)

    def __load_partial_response(self, tables):
        self._data = self._response.load_tables(tables)

    def get_tables(self):
        return self._data.keys()

    def get_table(self, table_id):
        if table_id not in TeamTables and table_id not in self._data.keys():
            raise InvalidTableName(table_id)
        return self._data[table_id.name]


lakers = TeamStats(Team.LOS_ANGELES_LAKERS, 2023)