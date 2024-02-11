from brws.library.response import Response
from brws.library.endpoint import Endpoint

class PlusMinusResponse(Response):
    #TODO
    def process_data(self, **kwargs):
        data = {}
        try:
            table_element = self._find_elements('table', {'id': 'pbp'})
            data = table_element
        except Exception as e:
            print(e)
        return data


class PlusMinus(Endpoint):

    def __init__(self, game_reference, **kwargs):
        self._endpoint = f'boxscores/pbp/{game_reference}.html'
        self._response = PlusMinusResponse
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()

        self.get_request(**kwargs)
