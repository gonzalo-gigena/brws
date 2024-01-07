import re

from brs.library.http import HTTP, Response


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


class ShotChart(HTTP):
    __filters = []

    def __init__(self, game_reference):
        self._response = ShotChartResponse
        self._endpoint = 'boxscores/shot-chart/{game_reference}.html'.format(
            game_reference=game_reference
        )

        self.get_request()

    def get_request(self):
        self.send_request()
        self.__load_response()

    def __load_response(self):
        self._data = self._response.load_tables()

    def get_data(self):
        return self._data


chart = ShotChart('202012220BRK')
print(chart.get_data().keys())