import re

from brws.library.response import Response
from brws.library.endpoint import Endpoint


class ShotChartResponse(Response):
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
        
        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)
        
        self.get_request(load, save, rewrite)

