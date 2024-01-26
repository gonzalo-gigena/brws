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

    def __init__(self, game_reference, output=None, source=None, load=False, rewrite=False):
        self._endpoint = f'boxscores/shot-chart/{game_reference}.html'
        super().__init__(output, response=ShotChartResponse)
        
        self.get_request(load, rewrite)

