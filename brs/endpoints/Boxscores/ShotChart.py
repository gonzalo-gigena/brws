import re

from brs.library.response import Response
from brs.library.endpoint import Endpoint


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

    def __init__(self, game_reference):
        self._response = ShotChartResponse
        self._endpoint = 'boxscores/shot-chart/{game_reference}.html'.format(
            game_reference=game_reference
        )

        self.get_request()
