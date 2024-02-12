import re

from brws.library.response import Response
from brws.library.endpoint import Endpoint


class ShotChartResponse(Response):
    #TODO
    def process_data(self, **kwargs):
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

    def __init__(self, game_reference, **kwargs):
        self._endpoint = f'boxscores/shot-chart/{game_reference}.html'
        self._response = ShotChartResponse
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
