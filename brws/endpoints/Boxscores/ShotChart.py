import re

from brws.library.response import Response
from brws.library.endpoint import Endpoint


class ShotChartResponse(Response):
    def load_tables(self):
        pattern = '^wrapper-[A-Za-z]+'
        data = {}
        try:
            divs = self._find_elements('div', {'id': re.compile(pattern)})
            for div in divs:
                div_id = div.get('id')
                data[div_id] = div
        except Exception as e:
            print(e)
        return data


class ShotChart(Endpoint):

    def __init__(self, game_reference, load=False, rewrite=False):
        endpoint = 'boxscores/shot-chart/{game_reference}.html'.format(
            game_reference=game_reference
        )
        super().__init__(endpoint, response=ShotChartResponse)
        
        self.get_request(load, rewrite)

