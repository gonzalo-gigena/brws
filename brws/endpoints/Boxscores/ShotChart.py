import pandas as pd

from brws.endpoints.Boxscores.Rows import ShotCharRow
from brws.endpoints.types_ import GameReference
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponse


class ShotChartResponse(RawHtmlResponse):
  def process_data(self, **kwargs):
    rows = []

    div_elements = self._find_elements("//div[contains(@id, 'shots-')]")
    for div_element in div_elements:
      team = div_element.get('id').split('-')[-1]

      shot_divs = div_element.xpath('.//div')
      for shot_div in shot_divs:
        rows.append(ShotCharRow(shot_div, team).to_dict())

    return pd.DataFrame(rows)


class ShotChart(Endpoint):
  def __init__(self, game_reference: GameReference, **kwargs):
    super().__init__(
        f'boxscores/shot-chart/{game_reference}.html',
        kwargs.get('output', self._calling_directory()),
        response=ShotChartResponse,
    )

    self.get_request(**kwargs)
