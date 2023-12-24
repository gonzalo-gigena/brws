from brs.endpoints._types import Team, TeamYByYStatsTables, YByYStatsTypes
from brs.library.errors import InvalidTeamAbbreviation, InvalidTableName, InvalidType
from brs.library.http import HTTP, Response


class TeamYByYStatsResponse(Response):
    def load_response(self):
        df_table = self._find_table('stats')
        return df_table


class TeamYByYStats(HTTP):

    def __init__(self, team, table, stats_type, headers=None, timeout=10):
        if team not in Team:
            raise InvalidTeamAbbreviation(team)
        if table not in TeamYByYStatsTables:
            raise InvalidTableName(table)
        if stats_type not in YByYStatsTypes:
            raise InvalidType(stats_type, table)

        self._response = TeamYByYStatsResponse
        self._endpoint = 'teams/{team}/{table}{stats_type}.html'.format(
            team=team,
            table=table,
            stats_type=stats_type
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

    def get_table(self):
        return self._data


MilYByY = TeamYByYStats(Team.MILWAUKEE_BUCKS, TeamYByYStatsTables.OPPONENT_STATS, YByYStatsTypes.BASIC)

print(MilYByY.get_table())
