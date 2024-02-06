from brws.library.endpoint import Endpoint
from brws.library.response import Response


class PBPResponse(Response):
    def process_data(self, **kwargs):
        try:
            table_element = self._find_elements('table', {'id': table_id})
            data = table_element
        except Exception as e:
            print(e)
        return data


class PBP(Endpoint):

    def __init__(self, game_reference, **kwargs):
        self._endpoint = f'boxscores/pbp/{game_reference}.html'
        self._response = PBPResponse
        self._output = kwargs.get('output', self._calling_directory())
        super().__init__()
        
        load = kwargs.get('load', False)
        save = kwargs.get('save', False)
        rewrite = kwargs.get('rewrite', False)
        
        self.get_request(load, save, rewrite)
