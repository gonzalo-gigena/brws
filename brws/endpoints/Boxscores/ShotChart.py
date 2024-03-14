import pandas as pd

from brws.endpoints.Boxscores.Rows import ShotCharRow
from brws.library.response import Responsev2
from brws.library.endpoint import Endpoint


class ShotChartResponse(Responsev2):
    @property
    def div_query(self):
        return "//div[contains(@id, 'shots-')]"

    @property
    def shot_div_query(self):
        return './/div'

    def process_data(self, **kwargs):
        rows = []

        div_elements = self._find_elements(self.div_query)
        for div_element in div_elements:
            team = div_element.get('id').split('-')[-1]

            shot_divs = div_element.xpath(self.shot_div_query)
            for shot_div in shot_divs:
                rows.append(ShotCharRow(shot_div, team).to_dict())

        return pd.DataFrame(rows)


class ShotChart(Endpoint):

    def __init__(self, game_reference, **kwargs):
        super().__init__(
            f'boxscores/shot-chart/{game_reference}.html',
            kwargs.get('output', self._calling_directory()),
            response = ShotChartResponse
        )

        self.get_request(**kwargs)
