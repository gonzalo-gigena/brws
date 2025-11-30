import pandas as pd

from brws.endpoints.Playoffs.Tables import PlayoffsTables
from brws.endpoints.types_ import Leagues
from brws.library.constants import SEASON_END_YEAR
from brws.library.endpoint import Endpoint
from brws.library.rawHtmlResponse import RawHtmlResponse
from brws.library.Row import LeadersRow


class LeadersResponse(RawHtmlResponse):
  def process_data(self, **kwargs):
    table_id = kwargs['table']
    div_element = self._find_elements(f"//div[@id='{table_id}']")[0]
    table_elements = div_element.xpath(".//table[@class='columns']")

    rows = []
    for table_element in table_elements:
      rows.append(LeadersRow(table_element).to_dict())

    return pd.DataFrame(rows)


class Leaders(Endpoint):
  def __init__(self, league: Leagues, season_end_year: int = SEASON_END_YEAR, **kwargs):
    self._check_league(league, season_end_year)

    super().__init__(
        f'playoffs/{league}_{season_end_year}_leaders.html',
        kwargs.get('output', self._calling_directory()),
        response=LeadersResponse,
        table=PlayoffsTables.LEADERS,
    )

    self.get_request(**kwargs)
