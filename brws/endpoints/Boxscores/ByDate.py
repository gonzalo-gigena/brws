import pandas as pd

from brws.endpoints.Boxscores.Rows import ByDateRow
from brws.library.response import Responsev2
from brws.library.endpoint import Endpoint


class ByDateResponse(Responsev2):

    @property
    def div_query(self):
        return "//div[contains(@class, 'game_summary')]"

    def process_data(self, **kwargs):
        games_div = self._find_elements(self.div_query)

        rows = []
        for div in games_div:
            table_element = div.xpath(".//table[@class='teams']")[0]
            rows.append(ByDateRow(table_element).to_dict())

        print(pd.DataFrame(rows))

        return pd.DataFrame(rows)


class ByDate(Endpoint):

    def __init__(self, day, month, year, **kwargs):
        self._check_date(day, month, year)

        super().__init__(
            f'boxscores/?month={month}&day={day}&year={year}',
            kwargs.get('output', self._calling_directory()),
            response = ByDateResponse
        )

        self.get_request(**kwargs)
