from brws.endpoints.types_ import TeamYByYStatsTables, YByYStatsTypes
from brws.library.endpoint import Endpoint


class YByYStats(Endpoint):

    def __init__(self, team, table, stats_type, **kwargs):
        self._check_team(team)
        self._check_table(table, TeamYByYStatsTables)
        self._check_type(stats_type, table, YByYStatsTypes)

        self._endpoint = f'teams/{team}/{table}{stats_type}.html'
        self._table = 'stats'
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__(
            f'teams/{team}/{table}{stats_type}.html',
            kwargs.get('output', self._calling_directory()),
            table = 'stats'
        )

        self.get_request(**kwargs)
