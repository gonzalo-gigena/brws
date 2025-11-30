from brws.endpoints.Team.Tables import TeamTables, TeamYByYStatsTables, YByYStatsTypes
from brws.endpoints.types_ import Team
from brws.library.endpoint import Endpoint


class YByYStats(Endpoint):
  def __init__(self, team: Team, table: TeamYByYStatsTables, stats_type: YByYStatsTypes, **kwargs):
    self._check_team(team)
    self._check_table(table, TeamYByYStatsTables)
    self._check_type(stats_type, table, YByYStatsTypes)

    super().__init__(
        f'teams/{team}/{table}{stats_type}.html',
        kwargs.get('output', self._calling_directory()),
        table=TeamTables.YBYSTATS,
    )

    self.get_request(**kwargs)
