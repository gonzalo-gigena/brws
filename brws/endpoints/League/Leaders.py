import pandas as pd

from brws.endpoints.League.Rows import LeadersRow
from brws.endpoints.League.Tables import LeaguesTables
from brws.library.response import Responsev2
from brws.library.endpoint import Endpoint

class LeadersResponse(Responsev2):
    def process_data(self, **kwargs):
        table_id = kwargs['table']
        div_element = self._find_elements(f"//div[@id='{table_id}']")[0]
        table_elements = div_element.xpath(".//table[@class='columns']")

        rows = []
        for table_element in table_elements:
            rows.append(LeadersRow(table_element).to_dict())

        return pd.DataFrame(rows)

class Leaders(Endpoint):

    def __init__(self, league, season_end_year, **kwargs):
        self._check_league(league, season_end_year)

        super().__init__(
            f'leagues/{league}_{season_end_year}_leaders.html',
            kwargs.get('output', self._calling_directory()),
            response = LeadersResponse,
            table = LeaguesTables.LEADERS
        )

        self.get_request(**kwargs)
