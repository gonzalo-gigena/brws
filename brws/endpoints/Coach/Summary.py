import pandas as pd

from brws.endpoints.Coach.Rows import RecordRow
from brws.endpoints.Coach.Tables import CoachTables
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponseMultiTable


class SummaryResponse(RawHtmlResponseMultiTable):
  # TODO complete
  rowClasses = {}


class Summary(Endpoint):
  def __init__(self, coach_reference, **kwargs):
    super().__init__(
        f'coaches/{coach_reference}.html',
        kwargs.get('output', self._calling_directory()),
        response=SummaryResponse,
        tables=CoachTables,
    )

    self.get_request(**kwargs)
