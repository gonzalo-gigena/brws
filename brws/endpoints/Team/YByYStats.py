from brws.endpoints.types_ import Team, TeamYByYStatsTables, YByYStatsTypes
from brws.library.endpoint import Endpoint


class YByYStats(Endpoint):

    def __init__(self, team, table, stats_type, output=None, source=None, load=False, rewrite=False):
        self._check_team(team)
        self._check_table(table, TeamYByYStatsTables)
        self._check_type(stats_type, table, YByYStatsTypes)

        self._endpoint = f'teams/{team}/{table}{stats_type}.html'
        super().__init__(output)

        self._table = 'stats'
        self.get_request(load, rewrite)


MilYByY = YByYStats(Team.MILWAUKEE_BUCKS, TeamYByYStatsTables.OPPONENT_STATS, YByYStatsTypes.BASIC)

print(MilYByY.get_table())
