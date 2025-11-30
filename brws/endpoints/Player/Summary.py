from typing import List

from brws.endpoints.Player.Tables import PlayersTable
from brws.endpoints.types_ import PlayerReference
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseMultiTable


class SummaryResponse(RawHtmlResponseMultiTable):
  # TODO complete
  rowClasses = {}


class Summary(Endpoint):
  def __init__(self, player_reference: PlayerReference, tables: List[PlayersTable] | None = None, **kwargs):
    self._check_tables(tables, PlayersTable)

    super().__init__(
        f'players/{player_reference[0]}/{player_reference}.html',
        kwargs.get('output', self._calling_directory()),
        tables=tables or PlayersTable,
    )

    self.get_request(**kwargs)
