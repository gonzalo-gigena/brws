import pandas as pd

from brws.endpoints.Boxscores.Rows import ByDateRow
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponse


class ByDateResponse(RawHtmlResponse):
  def process_data(self, **kwargs):
    games_div = self._find_elements("//div[contains(@class, 'game_summary')]")

    rows = []
    for div in games_div:
      table_element = div.xpath(".//table[@class='teams']")[0]
      rows.append(ByDateRow(table_element).to_dict())

    return pd.DataFrame(rows)


class ByDate(Endpoint):
  def __init__(self, day: int, month: int, year: int, **kwargs):
    self._check_date(day, month, year)

    super().__init__(
        f'boxscores/?month={month}&day={day}&year={year}',
        kwargs.get('output', self._calling_directory()),
        response=ByDateResponse,
    )

    self.get_request(**kwargs)
