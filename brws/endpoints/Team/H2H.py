from brws.endpoints.Team.Tables import TeamTables
from brws.endpoints.types_ import Team
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseSingleTable


class H2HResponse(RawHtmlResponseSingleTable):
  # TODO define the H2HRow
  rowClass = H2HRow


class H2H(Endpoint):
  def __init__(self, team: Team, **kwargs):
    self._check_team(team)

    super().__init__(
        f'teams/{team}/head2head.html',
        kwargs.get('output', self._calling_directory()),
        table=TeamTables.HEAD_2_HEAD,
        response=H2HResponse
    )

    self.get_request(**kwargs)
