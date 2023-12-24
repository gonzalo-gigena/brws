from brs.endpoints._types import Team, TeamTables
from brs.library.errors import InvalidTeamAbbreviation, InvalidTableName
from brs.library.http import HTTP, Response


class TeamResponse(Response):
    """
    Not all tables are always available, for instance injuries table
    """
    def load_response(self):
        data = {}
        for table_id in TeamTables:
            try:
                df_table = self._find_table(table_id)
                data[table_id.name] = df_table
            except:
                pass
        return data


class TeamStats(HTTP):

    def __init__(self, team, season_end_year, headers=None, timeout=10):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)
        self._response = TeamResponse
        self._endpoint = 'teams/{team}/{season_end_year}.html'.format(
            team=team,
            season_end_year=season_end_year
        )

        if headers is not None:
            self._headers = headers
        self._timeout = timeout

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_response()

    def get_tables(self):
        return self._data.keys()

    def get_table(self, table_id):
        if table_id not in TeamTables and table_id not in self._data.keys():
            raise InvalidTableName(table_id)
        return self._data[table_id.name]


lakers = TeamStats(Team.LOS_ANGELES_LAKERS, 2024)

print(lakers.get_table(TeamTables.INJURY))
